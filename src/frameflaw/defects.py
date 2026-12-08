"""Defect generators: hydrolysed linkages, missing linkers and nodes, edges, stacking faults.

The workflow is::

    fw = Framework(atoms)              # finds linkages, building blocks, symmetry
    specs = fw.missing_linkers()       # candidate defects (atom sets, nothing built yet)
    defects = fw.unique(specs)         # one representative per symmetry orbit
    for d in defects: d.atoms          # capped, chemically valid defect cells

Every defect keeps the stoichiometry needed for a formation energy: the
monomers it releases (fully capped, as free molecules) and the atoms added as
terminal groups, so :mod:`frameflaw.energetics` can balance the reaction with
water (or HCN for triazines) automatically.
"""

from __future__ import annotations

import warnings
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field

import numpy as np
from ase import Atoms

try:  # shared implementation (reticore >= 0.2.2), with the bundled copy as fallback
    from reticore import symmetry
except ImportError:  # pragma: no cover
    from . import symmetry
from .graph import BondGraph, bond_graph, mic_vector
from .linkages import LINKAGES, LinkageUnit, cap_positions, find_linkages

KINDS = ("hydrolysis", "missing_linker", "missing_node", "edge", "stacking_fault")

#: Monomer functional group left on each side of a broken bond, for labels.
MONOMER_GROUP = {
    "imine": ("aldehyde", "amine"),
    "ketoenamine": ("Tp (aldehyde/enol)", "amine"),
    "boronate": ("boronic acid", "catechol"),
    "triazine": ("triazine", "nitrile"),
}


@dataclass(frozen=True)
class DefectSpec:
    """A candidate defect described by atom sets of the pristine cell (nothing built yet)."""

    kind: str
    removed: frozenset[int] = frozenset()
    cut: tuple[tuple[int, int], ...] = ()
    """Linkage bonds ``(e, n)`` broken by this defect."""
    open_groups: tuple[tuple[tuple[int, ...], tuple[int, ...]], ...] = ()
    """``(e_atoms, n_atoms)`` pairs whose ends are pushed apart (bond broken, both ends kept)."""
    shifted: frozenset[int] = frozenset()
    shift: tuple[float, float, float] = (0.0, 0.0, 0.0)
    tag: str = ""
    """Extra label part, e.g. the stacking shift name or the edge direction."""

    def key_atoms(self) -> set[int]:
        s = set(self.removed) | set(self.shifted)
        for e, n in self.cut:
            s.update((e, n))
        return s


@dataclass
class Block:
    """A building block (monomer residue) between linkage bonds."""

    index: int
    atoms: list[int]
    bonds: list[tuple[int, int]]
    """Linkage bonds ``(e, n)`` with one end in this block."""
    neighbors: set[int]
    side: str
    """``"e"`` (aldehyde/boronic acid/triazine side) or ``"n"`` (amine/catechol/aryl side)."""
    role: str
    """``"node"`` (3+ connections), ``"linker"`` (2) or ``"terminal"`` (1)."""
    centroid: np.ndarray
    formula: str = ""


@dataclass
class Defect:
    """A built defect cell plus everything needed to compute its formation energy."""

    atoms: Atoms
    kind: str
    label: str
    linkage: str
    specs: tuple[DefectSpec, ...]
    multiplicity: int = 1
    released: list[Atoms] = field(default_factory=list)
    """Capped monomers released by the defect, as free molecules."""
    added: list[int] = field(default_factory=list)
    """Indices (in ``atoms``) of terminal-group atoms added by capping."""
    index_map: dict[int, int] = field(default_factory=dict)
    """Pristine index -> defect index for every atom that was kept."""
    center: np.ndarray = field(default_factory=lambda: np.zeros(3))
    n_bonds_broken: int = 0

    def region(self, radius: float = 6.0) -> list[int]:
        """Indices of atoms within ``radius`` of the defect centre (minimum image)."""
        from ase.geometry import get_distances

        kw = {"cell": self.atoms.cell, "pbc": self.atoms.pbc} if self.atoms.pbc.any() else {}
        _, d = get_distances(self.center.reshape(1, 3), self.atoms.positions, **kw)
        return [int(i) for i in np.where(d[0] <= radius)[0]]

    def summary(self) -> dict:
        return {
            "label": self.label,
            "kind": self.kind,
            "linkage": self.linkage,
            "multiplicity": self.multiplicity,
            "natoms": len(self.atoms),
            "formula": self.atoms.get_chemical_formula(),
            "bonds_broken": self.n_bonds_broken,
            "released": [m.get_chemical_formula() for m in self.released],
            "added_atoms": len(self.added),
            "center": [round(float(x), 4) for x in self.center],
        }


class Framework:
    """A pristine framework analysed for linkages, building blocks and symmetry.

    Parameters
    ----------
    atoms:
        The pristine cell, usually a supercell big enough that periodic images
        of a defect are 10 A or more apart (see :func:`frameflaw.build.supercell`).
    symprec:
        spglib tolerance used for symmetry reduction. ``None`` disables it.
    """

    def __init__(self, atoms: Atoms, symprec: float | None = 0.1, linkages: Iterable[str] | None = None):
        self.atoms = atoms.copy()
        self.atoms.info = dict(atoms.info)
        self.graph: BondGraph = bond_graph(self.atoms)
        self.units: list[LinkageUnit] = find_linkages(self.graph, linkages)
        if not self.units:
            raise ValueError("No supported linkage found; see frameflaw.linkages.LINKAGES")
        self.bond_linkage: dict[tuple[int, int], str] = {
            b: u.linkage for u in self.units for b in u.bonds
        }
        self.linkage = max({u.linkage for u in self.units},
                           key=lambda n: sum(u.linkage == n for u in self.units))
        self.perms = symmetry.atom_permutations(self.atoms, symprec) if symprec else [np.arange(len(atoms))]
        self.blocks = self._blocks()
        self.layers = self._layers()

    # ------------------------------------------------------------------ analysis

    @property
    def spacegroup(self) -> str:
        return symmetry.spacegroup(self.atoms)

    def _blocks(self) -> list[Block]:
        bonds = list(self.bond_linkage)
        comps = self.graph.components(cut=bonds)
        owner = {i: k for k, c in enumerate(comps) for i in c}
        blocks = []
        for k, comp in enumerate(comps):
            members = set(comp)
            mine = [(e, n) for e, n in bonds if (e in members) != (n in members)]
            nbr = {owner[n] if e in members else owner[e] for e, n in mine}
            e_count = sum(e in members for e, _ in mine)
            side = "e" if e_count >= len(mine) - e_count else "n"
            nconn = len(nbr)
            role = "node" if nconn >= 3 else "linker" if nconn == 2 else "terminal"
            pos = self.graph.unwrapped_positions(comp)
            cen = pos.mean(axis=0)
            if self.atoms.pbc.any():
                from ase.geometry import wrap_positions

                cen = wrap_positions(cen.reshape(1, 3), self.atoms.cell, pbc=self.atoms.pbc)[0]
            formula = Atoms([self.atoms[i].symbol for i in comp]).get_chemical_formula()
            blocks.append(Block(k, sorted(comp), mine, nbr, side, role, cen, formula))
        return blocks

    def _layers(self) -> list[list[int]]:
        comps = self.graph.components()
        if len(comps) < 2:
            return [list(range(len(self.atoms)))]
        frac_z = [np.angle(np.exp(2j * np.pi * self.atoms.get_scaled_positions()[c, 2]).mean())
                  for c in comps]
        return [comps[k] for k in np.argsort(frac_z)]

    def describe(self) -> dict:
        from .linkages import linkage_summary

        roles: dict[str, list[str]] = {}
        for b in self.blocks:
            roles.setdefault(f"{b.role}[{b.side}]", []).append(b.formula)
        return {
            "formula": self.atoms.get_chemical_formula(),
            "natoms": len(self.atoms),
            "spacegroup": self.spacegroup,
            "symmetry_operations": len(self.perms),
            "linkages": linkage_summary(self.units),
            "blocks": {k: {"count": len(v), "formula": sorted(set(v))} for k, v in roles.items()},
            "layers": len(self.layers),
        }

    # ------------------------------------------------------------------ candidates

    def hydrolysis(self) -> list[DefectSpec]:
        """One broken linkage (both ends stay, capped and pushed apart). Adds water."""
        out = []
        for u in self.units:
            if not LINKAGES[u.linkage].hydrolysable:
                continue
            out.append(DefectSpec("hydrolysis", cut=u.bonds, open_groups=((u.e_atoms, u.n_atoms),)))
        return out

    def _missing(self, role: str) -> list[DefectSpec]:
        kind = "missing_linker" if role == "linker" else "missing_node"
        return [DefectSpec(kind, removed=frozenset(b.atoms), cut=tuple(b.bonds), tag=b.side)
                for b in self.blocks if b.role == role]

    def missing_linkers(self) -> list[DefectSpec]:
        """Remove one ditopic building block and cap its partners."""
        return self._missing("linker")

    def missing_nodes(self) -> list[DefectSpec]:
        """Remove one tritopic (or higher) building block and cap its partners."""
        return self._missing("node")

    def edges(self, axis: int = 0, width: float = 0.5) -> list[DefectSpec]:
        """Cut the layers into ribbons by removing a stripe of building blocks.

        All blocks whose centroid lies in a slab of fractional ``width`` along
        cell ``axis`` are removed, which exposes two edges and leaves vacuum
        between periodic ribbons. One candidate per distinct stripe offset;
        use a supercell along ``axis`` so the gap is at least ~10 A.
        """
        frac = np.array([np.linalg.solve(np.array(self.atoms.cell).T, b.centroid)[axis] % 1.0
                         for b in self.blocks])
        out = []
        seen = set()
        for start in sorted(set(np.round(frac, 3))):
            rel = (frac - start) % 1.0
            chosen = [b for b, r in zip(self.blocks, rel) if r < width - 1e-6]
            removed = frozenset(i for b in chosen for i in b.atoms)
            if not removed or removed in seen or len(removed) == len(self.atoms):
                continue
            rest = [i for i in range(len(self.atoms)) if i not in removed]
            if not all(self.graph.is_periodic(c) for c in self.graph.components(within=rest)):
                continue  # would leave isolated molecules, not ribbons
            seen.add(removed)
            cut = tuple(sorted({bd for b in chosen for bd in b.bonds}))
            out.append(DefectSpec("edge", removed=removed, cut=cut, tag=f"axis{axis}"))
        gap = width * self.atoms.cell.lengths()[axis]
        if gap < 10.0:
            warnings.warn(f"Edge stripe is only {gap:.1f} A wide; ribbons will interact. "
                          "Use a larger supercell along this axis.", stacklevel=2)
        return out

    def stacking_shifts(self) -> dict[str, np.ndarray]:
        """Named lateral shifts for stacking faults, from the primitive cell.

        ``AB``: staggered (graphite-like) offset; ``slip_a`` / ``slip_ab``:
        1.4 A slip along a or a+b, typical of slipped-AA COF stacking.
        """
        prim = np.array(self.atoms.info.get("primitive_cell", self.atoms.cell))
        a, b = prim[0], prim[1]
        ab = a + b
        return {
            "AB": (a + 2 * b) / 3 if abs(np.dot(a, b) / np.dot(a, a) + 0.5) < 0.05 else (a + b) / 2,
            "slip_a": 1.4 * a / np.linalg.norm(a),
            "slip_ab": 1.4 * ab / np.linalg.norm(ab),
        }

    def stacking_faults(self, shifts: dict[str, Sequence[float]] | None = None) -> list[DefectSpec]:
        """Shift one layer laterally relative to the others (needs >= 2 layers in the cell)."""
        if len(self.layers) < 2:
            raise ValueError("Stacking faults need at least two layers; use supercell(atoms, (1, 1, 2))")
        shifts = shifts or self.stacking_shifts()
        return [DefectSpec("stacking_fault", shifted=frozenset(layer), shift=tuple(float(x) for x in v),
                           tag=name)
                for name, v in shifts.items() for layer in self.layers]

    def candidates(self, kinds: Iterable[str] = ("hydrolysis", "missing_linker", "missing_node"),
                   edge_axis: int = 0, edge_width: float = 0.5) -> list[DefectSpec]:
        out: list[DefectSpec] = []
        for k in kinds:
            if k == "hydrolysis":
                out += self.hydrolysis()
            elif k == "missing_linker":
                out += self.missing_linkers()
            elif k == "missing_node":
                out += self.missing_nodes()
            elif k == "edge":
                out += self.edges(edge_axis, edge_width)
            elif k == "stacking_fault":
                out += self.stacking_faults()
            else:
                raise ValueError(f"Unknown defect kind {k!r}; choose from {KINDS}")
        return out

    # ------------------------------------------------------------------ reduction and building

    def reduce(self, specs: Sequence[DefectSpec]) -> list[tuple[DefectSpec, int]]:
        """Symmetry-unique specs with their multiplicities."""
        groups = symmetry.reduce(specs, lambda s: s.key_atoms(), self.perms,
                                 extra_key=lambda s: (s.kind, s.tag))
        return [(rep, mult) for rep, mult, _ in groups]

    def unique(self, specs: Sequence[DefectSpec], opening: float | None = None) -> list[Defect]:
        """Build one defect per symmetry orbit, labelled ``kind-NN``."""
        out = []
        counters: dict[str, int] = {}
        for spec, mult in self.reduce(specs):
            base = spec.kind + (f"-{spec.tag}" if spec.tag else "")
            counters[base] = counters.get(base, 0) + 1
            d = self.build(spec, label=f"{base}-{counters[base]:02d}", opening=opening)
            d.multiplicity = mult
            out.append(d)
        return out

    def enumerate(self, kinds: Iterable[str] = ("hydrolysis", "missing_linker", "missing_node"),
                  **kw) -> list[Defect]:
        """Shortcut: :meth:`candidates` then :meth:`unique`."""
        return self.unique(self.candidates(kinds, **kw))

    def build(self, *specs: DefectSpec, label: str | None = None, opening: float | None = None) -> Defect:
        """Build the defect cell for one or more (non-overlapping) specs."""
        g, src = self.graph, self.atoms
        removed: set[int] = set()
        cut: list[tuple[int, int]] = []
        groups = []
        shifted: dict[int, np.ndarray] = {}
        for s in specs:
            if removed & s.removed:
                raise ValueError("Defect specs overlap")
            removed |= s.removed
            cut += [b for b in s.cut if b not in cut]
            groups += list(s.open_groups)
            for i in s.shifted:
                shifted[i] = shifted.get(i, np.zeros(3)) + np.array(s.shift)
        work = src.copy()
        for i, v in shifted.items():
            work.positions[i] += v

        # push apart the two ends of bonds that break while both ends stay
        cutset = {frozenset(b) for b in cut}
        for e_atoms, n_atoms in groups:
            link = LINKAGES[self.bond_linkage[next(b for b in cut if b[0] in e_atoms)]]
            delta = link.opening if opening is None else opening
            if delta > 0:
                self._open(work, e_atoms, n_atoms, delta)

        # terminal groups on kept atoms
        # terminal groups on kept atoms; a group that clashes with the framework or with
        # another new group (e.g. three nitriles pointing into a small triazine vacancy)
        # is replaced by the linkage's fallback group
        keep_idx = [i for i in range(len(src)) if i not in removed]
        groups_out: list[list[tuple[str, np.ndarray]]] = []
        jobs = []
        for e, n in cut:
            link = LINKAGES[self.bond_linkage[(e, n)]]
            v = g.vector(e, n)
            for atom, cap, fallback, direction in ((e, link.cap_e, link.fallback_e, v),
                                                   (n, link.cap_n, link.fallback_n, -v)):
                if atom not in removed:
                    kept = [mic_vector(work, work.positions[atom], work.positions[j])
                            for j in g.neighbors(atom)
                            if j not in removed and frozenset((atom, j)) not in cutset]
                    jobs.append((atom, cap, fallback, direction, kept))
        for atom, cap, fallback, direction, kept in jobs:
            groups_out.append(cap_positions(work, atom, direction, cap, kept))
        for k, (atom, cap, fallback, direction, kept) in enumerate(jobs):
            if fallback is None or not self._clashes(work, keep_idx, atom, groups_out, k):
                continue
            groups_out[k] = cap_positions(work, atom, direction, fallback, kept)
        caps: list[tuple[str, np.ndarray]] = []
        for k, (atom, *_rest) in enumerate(jobs):
            host = work + Atoms([s for s, _ in caps], positions=[p for _, p in caps]) if caps else work
            if any(s == "H" for s, _ in groups_out[k]) and len(groups_out[k]) > 1:
                # re-place hydrogens now that earlier groups exist (least-crowded side)
                cap_name = _cap_name(groups_out[k])
                groups_out[k] = cap_positions(host, atom, jobs[k][3], cap_name, jobs[k][4])
            caps += groups_out[k]

        keep = [i for i in range(len(src)) if i not in removed]
        out = work[keep]
        index_map = {old: new for new, old in enumerate(keep)}
        added = list(range(len(out), len(out) + len(caps)))
        if caps:
            out += Atoms([s for s, _ in caps], positions=[p for _, p in caps], cell=out.cell, pbc=out.pbc)
        if out.pbc.any():
            out.wrap()
        out.info = {k: v for k, v in src.info.items() if k in ("primitive_cell", "supercell", "interlayer")}

        released = self._released(removed)
        centre_atoms = sorted(removed or {a for b in cut for a in b} or set(shifted))
        if centre_atoms:
            pos = g.unwrapped_positions(centre_atoms) if len(centre_atoms) > 1 else src.positions[centre_atoms]
            center = pos.mean(axis=0)
        else:
            center = np.zeros(3)
        kind = specs[0].kind if len({s.kind for s in specs}) == 1 else "mixed"
        linkages = {self.bond_linkage[b] for b in cut} or {self.linkage}
        d = Defect(out, kind, label or kind, "+".join(sorted(linkages)), tuple(specs),
                   released=released, added=added, index_map=index_map, center=center,
                   n_bonds_broken=len(cut))
        d.atoms.info["defect"] = d.summary()
        return d

    @staticmethod
    def _clashes(work: Atoms, keep_idx, atom: int, groups, k: int, tol: float = 1.1) -> bool:
        from ase.geometry import get_distances

        mine = np.array([p for _, p in groups[k]])
        others = [work.positions[i] for i in keep_idx if i != atom]
        others += [p for j, grp in enumerate(groups) if j != k for _, p in grp]
        kw = {"cell": work.cell, "pbc": work.pbc} if work.pbc.any() else {}
        _, d = get_distances(mine, np.array(others), **kw)
        return bool(d.min() < tol)

    def _open(self, work: Atoms, e_atoms, n_atoms, delta: float, depth: int = 8) -> None:
        """Move the two ends apart along the broken bond, with the shift fading
        over ``depth`` bonds so the strain is spread over the framework.
        Hydrogens move with their heavy atom."""
        g = self.graph
        u = np.mean([g.vector(e, n) for e in e_atoms for n in n_atoms if g.bonded(e, n)], axis=0)
        u /= np.linalg.norm(u)
        heavy = [i for i in range(len(work)) if work[i].symbol != "H"]
        hydrogens = [i for i in range(len(work)) if work[i].symbol == "H"]
        e_side = g.shells(e_atoms, depth, blocked=set(n_atoms) | set(hydrogens))
        n_side = g.shells(n_atoms, depth, blocked=set(e_atoms) | set(hydrogens))
        both = set(e_side) & set(n_side)
        shift = np.zeros((len(work), 3))
        for side, sign in ((e_side, -1.0), (n_side, 1.0)):
            for i, k in side.items():
                if i not in both:
                    shift[i] = sign * 0.5 * delta * (1.0 - k / (depth + 1)) * u
        for h in hydrogens:
            parents = [j for j in g.neighbors(h) if j in heavy]
            if parents:
                shift[h] = shift[parents[0]]
        work.positions += shift

    def _released(self, removed: set[int]) -> list[Atoms]:
        """Each removed building block as a free, fully capped monomer molecule."""
        if not removed:
            return []
        g = self.graph
        out = []
        for comp in g.components(cut=list(self.bond_linkage), within=removed):
            members = set(comp)
            pos = g.unwrapped_positions(comp)
            mol = Atoms([self.atoms[i].symbol for i in comp], positions=pos)
            local = {i: k for k, i in enumerate(comp)}
            caps: list[tuple[str, np.ndarray]] = []
            for (e, n), name in self.bond_linkage.items():
                link = LINKAGES[name]
                for atom, partner, cap, v in ((e, n, link.cap_e, g.vector(e, n)),
                                              (n, e, link.cap_n, g.vector(n, e))):
                    if atom not in members:
                        continue
                    k = local[atom]
                    kept = [pos[local[j]] - pos[k] for j in g.neighbors(atom)
                            if j in members and j != partner]
                    host = mol + Atoms([s for s, _ in caps], positions=[p for _, p in caps]) if caps else mol
                    caps += cap_positions(host, k, v, cap, kept)
            if caps:
                mol += Atoms([s for s, _ in caps], positions=[p for _, p in caps])
            mol.center(vacuum=6.0)
            mol.pbc = True
            out.append(mol)
        return out


def _cap_name(group: list[tuple[str, np.ndarray]]) -> str:
    symbols = "".join(sorted(s for s, _ in group))
    return {"H": "H", "O": "O", "HO": "OH", "HH": "H2", "CN": "CN"}[symbols]


# ---------------------------------------------------------------------- convenience


def enumerate_defects(atoms: Atoms, kinds: Iterable[str] = ("hydrolysis", "missing_linker", "missing_node"),
                      symprec: float | None = 0.1, **kw) -> list[Defect]:
    """Find linkages, enumerate defects of ``kinds`` and return one per symmetry orbit.

    >>> from frameflaw.build import model_cof, supercell
    >>> cof = supercell(model_cof("imine"), (1, 1, 2))
    >>> [(d.label, d.multiplicity) for d in enumerate_defects(cof, ["missing_linker"])]
    [('missing_linker-n-01', 6)]
    """
    return Framework(atoms, symprec=symprec).enumerate(kinds, **kw)


def random_defects(fw: Framework, specs: Sequence[DefectSpec], n: int, seed: int = 0,
                   min_separation: float = 0.0, max_tries: int = 1000) -> Defect:
    """Combine ``n`` randomly chosen, non-overlapping candidate defects in one cell.

    Useful for defect-concentration series. ``min_separation`` (A) is the
    smallest allowed distance between the atom sets of different defects.
    """
    rng = np.random.default_rng(seed)
    for _ in range(max_tries):
        pick = [specs[i] for i in rng.choice(len(specs), size=n, replace=False)]
        sets = [s.key_atoms() for s in pick]
        if any(sets[a] & sets[b] for a in range(n) for b in range(a + 1, n)):
            continue
        if min_separation > 0 and n > 1:
            d = fw.atoms.get_all_distances(mic=True)
            if any(d[np.ix_(sorted(sets[a]), sorted(sets[b]))].min() < min_separation
                   for a in range(n) for b in range(a + 1, n)):
                continue
        return fw.build(*pick, label=f"{pick[0].kind}-x{n}-seed{seed}")
    raise RuntimeError(f"Could not place {n} non-overlapping defects; use a larger cell")
