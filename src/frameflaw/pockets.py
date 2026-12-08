"""New metal-binding pockets created by defects, handed on to the site/catalysis stack.

Breaking a linkage or removing a building block leaves donor groups behind:
amine and aldehyde pairs, catechols, enol/keto (acac-like) pairs, exposed
imine or triazine N. :func:`find_defect_pockets` finds positions where a
metal can bind two or three of them, and :func:`build_site_models` metalates
those pockets and adds reaction intermediates with every plausible spin state,
using the shared ``reticore`` site tools (``pip install frameflaw[dft]``).

Deprotonation rule when a metal binds: O-H donors (phenol, enol, catechol,
B-OH) lose their proton and become anionic; N-H donors (amines) stay neutral.
The suggested cell charge is therefore ``oxidation_state - n_deprotonated``,
so Co(II) in a catecholate pocket gives a neutral cell.
"""

from __future__ import annotations

import itertools
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field

import numpy as np
from ase import Atom, Atoms
from ase.geometry import get_distances

from .defects import Defect
from .graph import bond_graph, mic_vector


@dataclass
class Pocket:
    """A metal position bound by two or three donor atoms."""

    kind: str
    """Donor set, e.g. ``"N1O1"``, ``"O2"``."""
    center: np.ndarray
    donors: tuple[int, ...]
    normal: np.ndarray
    """Most open direction from the metal (for adsorbates)."""
    acidic_h: tuple[int, ...] = ()
    """O-H protons removed when a metal binds."""
    origin: str = ""
    multiplicity: int = 1
    equivalents: list[int] = field(default_factory=list)

    def to_site(self):
        """As a ``reticore.sites.Site`` (for reticore functions)."""
        from reticore.sites import Site

        return Site(self.kind, self.center, self.donors, self.normal, self.multiplicity)

    def to_dict(self) -> dict:
        return {"kind": self.kind, "center": [float(x) for x in self.center],
                "donors": [int(i) for i in self.donors], "normal": [float(x) for x in self.normal],
                "acidic_h": [int(i) for i in self.acidic_h], "origin": self.origin,
                "multiplicity": self.multiplicity}


def _kw(atoms: Atoms) -> dict:
    return {"cell": atoms.cell, "pbc": atoms.pbc} if atoms.pbc.any() else {}


def _donor_atoms(atoms: Atoms, g, candidates: Iterable[int]) -> list[int]:
    out = []
    for i in candidates:
        el = atoms[i].symbol
        heavy = [j for j in g.neighbors(i) if atoms[j].symbol != "H"]
        if el == "N" and len(heavy) <= 2 and len(g.neighbors(i)) <= 3:
            if len(heavy) == 2 and len(g.neighbors(i)) == 3:
                continue  # sp3/amide-like N-H with two heavy neighbours: poor donor
            out.append(i)
        elif el == "O" and len(heavy) == 1:
            out.append(i)
    return out


def find_defect_pockets(defect: Defect | Atoms, radius: float = 7.0, metal_donor: float = 2.0,
                        bite: tuple[float, float] = (2.2, 3.7), clearance: float = 1.55,
                        clearance_h: float = 1.3,
                        donors_within: float = 2.45) -> list[Pocket]:
    """Find bidentate (and, where a third donor is close, tridentate) pockets near a defect.

    Only donors within ``radius`` of the defect centre (or added by capping)
    are considered when a :class:`~frameflaw.defects.Defect` is given; with
    plain ``Atoms`` the whole cell is searched.
    """
    if isinstance(defect, Defect):
        atoms = defect.atoms
        near = set(defect.region(radius)) | set(defect.added)
        origin = defect.label
    else:
        atoms, near, origin = defect, set(range(len(defect))), ""
    g = bond_graph(atoms)
    donors = _donor_atoms(atoms, g, sorted(near))
    all_donors = _donor_atoms(atoms, g, range(len(atoms)))
    comp = {i: k for k, c in enumerate(g.components()) for i in c}
    pockets: list[Pocket] = []
    for a, b in itertools.combinations(donors, 2):
        if comp[a] != comp[b]:
            continue  # donors in different layers (or molecules)
        d_ab = mic_vector(atoms, atoms.positions[a], atoms.positions[b])
        dist = float(np.linalg.norm(d_ab))
        if not bite[0] <= dist <= bite[1]:
            continue
        shared = set(g.neighbors(a)) & set(g.neighbors(b))
        if g.bonded(a, b) or shared:
            continue  # 3- or 4-membered chelate rings are not useful pockets
        mid = atoms.positions[a] + 0.5 * d_ab
        axis = d_ab / dist
        back = np.zeros(3)
        for i in (a, b):
            for j in g.neighbors(i):
                if atoms[j].symbol != "H":
                    back += mic_vector(atoms, mid, atoms.positions[j])
        layer_n = _local_normal(atoms, g, (a, b))
        candidates = []
        inplane = np.cross(layer_n, axis)
        for sgn in (1.0, -1.0):
            v = sgn * inplane
            if np.dot(v, back) <= 0:  # away from the donors' own backbone
                candidates.append(v)
        if not candidates:
            candidates = [-back / (np.linalg.norm(back) or 1.0)]
        h = np.sqrt(max(metal_donor**2 - (dist / 2) ** 2, 0.36))
        best_for_pair = None
        for v in candidates:
            if np.linalg.norm(v) < 1e-6:
                continue
            v = v / np.linalg.norm(v)
            center = mid + h * v
            acidic = _acidic_h(atoms, g, (a, b))
            skip = {a, b, *acidic}
            others = [k for k in range(len(atoms)) if k not in skip]
            _, dd = get_distances(center.reshape(1, 3), atoms.positions[others], **_kw(atoms))
            dd = dd[0]
            # a third donor close to the metal joins the pocket instead of blocking it
            extra = [others[k] for k in np.where(dd < donors_within)[0] if others[k] in all_donors]
            limit = np.where(atoms.numbers[others] == 1, clearance_h, clearance)
            blocking = [others[k] for k in np.where(dd < limit)[0] if others[k] not in extra]
            if blocking or len(extra) > 1:
                continue
            members = tuple(sorted((a, b, *extra)))
            acidic = _acidic_h(atoms, g, members)
            symbols = sorted(atoms[i].symbol for i in members)
            kind = "".join(f"{s}{symbols.count(s)}" for s in sorted(set(symbols)))
            normal = _open_direction(atoms, center, layer_n, v, skip=set(members) | set(acidic))
            room = float(dd.min())
            if best_for_pair is None or room > best_for_pair[0]:
                best_for_pair = (room, Pocket(kind, center, members, normal, tuple(acidic), origin))
        if best_for_pair is not None:
            pockets.append(best_for_pair[1])
    return _dedupe(atoms, pockets)


def _local_normal(atoms: Atoms, g, idx: Sequence[int]) -> np.ndarray:
    vecs = []
    for i in idx:
        for j in g.neighbors(i):
            for k in g.neighbors(j):
                vecs.append(mic_vector(atoms, atoms.positions[i], atoms.positions[k]))
    vecs.append(mic_vector(atoms, atoms.positions[idx[0]], atoms.positions[idx[1]]))
    v = np.array([x for x in vecs if np.linalg.norm(x) > 1e-6])
    if len(v) < 2:
        return np.array([0.0, 0.0, 1.0])
    _, _, vt = np.linalg.svd(v - 0 * v.mean(axis=0))
    n = vt[-1]
    return n / np.linalg.norm(n)


def _acidic_h(atoms: Atoms, g, donors: Iterable[int]) -> list[int]:
    return sorted(j for i in donors if atoms[i].symbol == "O" for j in g.neighbors(i)
                  if atoms[j].symbol == "H")


def _open_direction(atoms: Atoms, center: np.ndarray, normal: np.ndarray, inplane: np.ndarray,
                    skip: set[int], probe: float = 2.0) -> np.ndarray:
    """The direction (out of plane either side, or in plane into the vacancy) with most room."""
    others = [k for k in range(len(atoms)) if k not in skip]
    best, best_c = normal, -1.0
    for v in (normal, -normal, inplane):
        p = center + probe * v / np.linalg.norm(v)
        _, d = get_distances(p.reshape(1, 3), atoms.positions[others], **_kw(atoms))
        if d.min() > best_c:
            best, best_c = v / np.linalg.norm(v), float(d.min())
    return best


def _dedupe(atoms: Atoms, pockets: list[Pocket], tol: float = 0.6) -> list[Pocket]:
    kept: list[Pocket] = []
    for p in sorted(pockets, key=lambda p: -len(p.donors)):
        if kept:
            _, d = get_distances(p.center.reshape(1, 3), np.array([k.center for k in kept]), **_kw(atoms))
            if (d[0] < tol).any():
                continue
        kept.append(p)
    return kept


def unique_pockets(atoms: Atoms, pockets: list[Pocket], decimals: int = 1) -> list[Pocket]:
    """Merge pockets with identical local environments (multiplicity counted)."""
    groups: dict[tuple, Pocket] = {}
    for k, p in enumerate(pockets):
        _, d = get_distances(p.center.reshape(1, 3), atoms.positions, **_kw(atoms))
        order = np.argsort(d[0])[:24]
        key = (p.kind, tuple(sorted((atoms[i].symbol, round(float(d[0][i]), decimals)) for i in order)))
        if key in groups:
            groups[key].multiplicity += 1
            groups[key].equivalents.append(k)
        else:
            p.multiplicity, p.equivalents = 1, [k]
            groups[key] = p
    return list(groups.values())


# ---------------------------------------------------------------------- metalation and models


@dataclass
class SiteModel:
    """One metalated defect pocket in one reaction state."""

    name: str
    atoms: Atoms
    metal: str
    metal_index: int
    pocket: Pocket
    state: str
    charge: int
    spin_options: list[int]

    def summary(self) -> dict:
        return {"name": self.name, "metal": self.metal, "metal_index": self.metal_index,
                "state": self.state, "charge": self.charge, "pocket": self.pocket.to_dict(),
                "unpaired_electron_options": self.spin_options, "natoms": len(self.atoms),
                "formula": self.atoms.get_chemical_formula()}


def metalate(atoms: Atoms, pocket: Pocket, element: str, oxidation_state: int = 2) -> tuple[Atoms, int, int]:
    """Put ``element`` in ``pocket``; remove acidic O-H protons.

    Returns ``(atoms, metal_index, suggested_cell_charge)``.
    """
    out = atoms.copy()
    out.append(Atom(element, pocket.center))
    metal = len(out) - 1
    if pocket.acidic_h:
        del out[list(pocket.acidic_h)]
        metal -= len(pocket.acidic_h)
    return out, metal, oxidation_state - len(pocket.acidic_h)


def build_site_models(atoms: Atoms, pockets: Sequence[Pocket], metals: Iterable[str], reaction: str,
                      oxidation_state: int = 2, prefix: str = "") -> list[SiteModel]:
    """Metalate each pocket and add every intermediate of ``reaction`` (reticore pathways)."""
    from reticore.adsorbates import add_adsorbate
    from reticore.reactions import get_pathway
    from reticore.spin import state_unpaired_options

    pathway = get_pathway(reaction)
    models = []
    for pid, pocket in enumerate(pockets):
        for metal in metals:
            host, mi, charge = metalate(atoms, pocket, metal, oxidation_state)
            base = f"{prefix}pocket{pid:02d}_{pocket.kind}_{metal}"
            states = [("clean", "*", host)]
            for ads in pathway.adsorbates:
                states.append((ads, f"*{ads}", add_adsorbate(host, mi, ads, pocket.normal)))
            for suffix, label, a in states:
                try:
                    spins = state_unpaired_options(metal, oxidation_state, a.numbers, charge)
                except ValueError:
                    spins = []
                models.append(SiteModel(f"{base}_{suffix}", a, metal, mi, pocket, label, charge, spins))
    return models


def reference_site_models(atoms: Atoms, metals: Iterable[str], reaction: str, oxidation_state: int = 2,
                          kinds: Iterable[str] = ("macrocycle",), prefix: str = "ideal_") -> list[SiteModel]:
    """Models of the *ideal* sites of a framework (e.g. Co-N4 in a porphyrin COF) for comparison.

    Uses ``reticore.sites.find_sites`` and ``place_metal`` so the ideal and the
    defect-derived sites are built and written in exactly the same way.
    """
    from reticore.adsorbates import add_adsorbate
    from reticore.metalate import place_metal
    from reticore.reactions import get_pathway
    from reticore.sites import find_sites, unique_sites
    from reticore.spin import state_unpaired_options

    pathway = get_pathway(reaction)
    models = []
    for sid, site in enumerate(unique_sites(atoms, find_sites(atoms, kinds=kinds))):
        pocket = Pocket(site.kind, site.center, tuple(site.donors), site.normal, origin="ideal",
                        multiplicity=site.multiplicity)
        for metal in metals:
            mm = place_metal(atoms, site, metal, oxidation_state=oxidation_state)
            base = f"{prefix}site{sid:02d}_{site.kind}_{metal}"
            states = [("clean", "*", mm.atoms)]
            states += [(ads, f"*{ads}", add_adsorbate(mm.atoms, mm.metal_index, ads, site.normal))
                       for ads in pathway.adsorbates]
            for suffix, label, a in states:
                try:
                    spins = state_unpaired_options(metal, oxidation_state, a.numbers, mm.formal_charge)
                except ValueError:
                    spins = []
                models.append(SiteModel(f"{base}_{suffix}", a, metal, mm.metal_index, pocket, label,
                                        mm.formal_charge, spins))
    return models
