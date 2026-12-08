"""Linkage-chemistry library: how COF linkages are recognised and how they break.

Each linkage knows

* how to find itself in a bond graph (element and connectivity rules, so any
  CIF works, not only structures built by FrameFlaw);
* which bond(s) break on hydrolysis or when a building block is missing;
* the chemically correct terminal group left on each side of a broken bond.

Every broken bond is labelled ``(e, n)``: ``e`` is the electrophilic end that
came from the aldehyde/boronic acid/nitrile monomer and ``n`` the nucleophilic
end that came from the amine/diol monomer (for triazines: ``e`` = ring carbon,
``n`` = aryl carbon).

=============  ====================================  ==================  ==================
Linkage        Broken bond                           e-side terminus     n-side terminus
=============  ====================================  ==================  ==================
imine          C(H)=N  (also hydrazone, azine)       -CHO   (aldehyde)   -NH2  (amine)
ketoenamine    C(H)-N(H) of the beta-ketoenamine     =CH-OH (enol)       -NH2  (amine)
boronate       B-O of the dioxaborole (both bonds)   -B(OH)2             -OH   (catechol)
triazine       C(ring)-C(aryl)                       C-H (on triazine)   -C#N  (nitrile)
=============  ====================================  ==================  ==================

Imine, beta-ketoenamine and boronate cleavage add one water per broken bond.
Triazine formation is irreversible, so triazine units are never "hydrolysed";
they only appear in missing-node / missing-linker defects, where unreacted
nitriles are left behind. Where a terminal group has no room (three nitriles
pointing into the small hole of a missing triazine), the linkage's fallback
group is used instead (aryl C-H for triazines) and the reaction is rebalanced.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable
from dataclasses import dataclass, field

import numpy as np
from ase import Atoms

from .graph import BondGraph, bond_graph

#: Bond lengths (A) used when terminal groups are added.
BOND = {
    ("C", "H"): 1.09, ("N", "H"): 1.01, ("O", "H"): 0.97, ("B", "H"): 1.19,
    ("C", "O"): 1.36, ("B", "O"): 1.36, ("C", "=O"): 1.22, ("C", "CN"): 1.44, ("C#N",): 1.16,
}


@dataclass(frozen=True)
class LinkageUnit:
    """One linkage in a structure: a group of bonds that break together."""

    linkage: str
    bonds: tuple[tuple[int, int], ...]
    """``(e, n)`` atom-index pairs, e = electrophile-derived end."""
    atoms: tuple[int, ...] = ()
    """Characteristic atoms of the unit (e.g. the C3N3 ring of a triazine)."""

    @property
    def e_atoms(self) -> tuple[int, ...]:
        return tuple(sorted({e for e, _ in self.bonds}))

    @property
    def n_atoms(self) -> tuple[int, ...]:
        return tuple(sorted({n for _, n in self.bonds}))


@dataclass(frozen=True)
class Linkage:
    name: str
    description: str
    cap_e: str
    """Terminal group added to the e atom when its bond breaks: ``O``, ``OH``, ``H``, ``H2``, ``CN``."""
    cap_n: str
    hydrolysable: bool
    opening: float
    """How far (A) the two ends are pushed apart when a bond breaks but both ends stay."""
    detect: Callable[[BondGraph], list[LinkageUnit]] = field(repr=False, compare=False)
    examples: tuple[str, ...] = ()
    fallback_e: str | None = None
    """Group used instead of ``cap_e`` when it would clash (no room in the vacancy)."""
    fallback_n: str | None = None


# --------------------------------------------------------------------------- detectors


def _sym(g: BondGraph, i: int) -> str:
    return g.atoms[i].symbol


def _detect_imine(g: BondGraph) -> list[LinkageUnit]:
    out = []
    for c in range(len(g.atoms)):
        if _sym(g, c) != "C" or g.degree(c) != 3 or sorted(g.symbols(c)) != ["C", "H", "N"]:
            continue
        n = next(j for j in g.neighbors(c) if _sym(g, j) == "N")
        if g.degree(n) != 2 or "H" in g.symbols(n):
            continue
        other = next(j for j in g.neighbors(n) if j != c)
        if _sym(g, other) not in ("C", "N"):
            continue
        if np.linalg.norm(g.vector(c, n)) > 1.36:
            continue
        out.append(LinkageUnit("imine", ((c, n),)))
    return out


def _has_terminal_o(g: BondGraph, i: int) -> int | None:
    for j in g.neighbors(i):
        if _sym(g, j) == "O" and g.degree(j) == 1:
            return j
    return None


def _detect_ketoenamine(g: BondGraph) -> list[LinkageUnit]:
    out = []
    for c in range(len(g.atoms)):
        if _sym(g, c) != "C" or g.degree(c) != 3 or sorted(g.symbols(c)) != ["C", "H", "N"]:
            continue
        n = next(j for j in g.neighbors(c) if _sym(g, j) == "N")
        if g.degree(n) != 3 or g.symbols(n).count("H") != 1:
            continue
        ring_c = next(j for j in g.neighbors(c) if _sym(g, j) == "C")
        keto = [o for k in g.neighbors(ring_c) if k != c for o in [_has_terminal_o(g, k)] if o is not None]
        if not keto:
            continue
        out.append(LinkageUnit("ketoenamine", ((c, n),), atoms=tuple(sorted(keto))))
    return out


def _detect_boronate(g: BondGraph) -> list[LinkageUnit]:
    out = []
    for b in range(len(g.atoms)):
        if _sym(g, b) != "B" or g.degree(b) != 3:
            continue
        os_ = [j for j in g.neighbors(b) if _sym(g, j) == "O"]
        if len(os_) != 2:
            continue
        cs = []
        for o in os_:
            other = [j for j in g.neighbors(o) if j != b]
            if g.degree(o) != 2 or _sym(g, other[0]) != "C":
                break
            cs.append(other[0])
        else:
            if g.bonded(cs[0], cs[1]):  # five-membered dioxaborole ring
                out.append(LinkageUnit("boronate", tuple((b, o) for o in sorted(os_)),
                                       atoms=(b, *sorted(os_), *sorted(cs))))
    return out


def _detect_triazine(g: BondGraph) -> list[LinkageUnit]:
    ring_c = [i for i in range(len(g.atoms))
              if _sym(g, i) == "C" and g.degree(i) == 3 and sorted(g.symbols(i)) == ["C", "N", "N"]]
    ring_c_set = set(ring_c)
    seen: set[frozenset] = set()
    out = []
    for c in ring_c:
        ns = [j for j in g.neighbors(c) if _sym(g, j) == "N" and g.degree(j) == 2]
        if len(ns) != 2:
            continue
        cs = {c}
        for n in ns:
            cs.update(j for j in g.neighbors(n) if j in ring_c_set)
        if len(cs) != 3:
            continue
        ring_n = {j for k in cs for j in g.neighbors(k) if _sym(g, j) == "N"}
        if len(ring_n) != 3:
            continue
        key = frozenset(cs | ring_n)
        if key in seen:
            continue
        seen.add(key)
        bonds = tuple((k, next(j for j in g.neighbors(k) if _sym(g, j) == "C")) for k in sorted(cs))
        out.append(LinkageUnit("triazine", bonds, atoms=tuple(sorted(key))))
    return out


LINKAGES: dict[str, Linkage] = {
    "imine": Linkage(
        "imine", "Schiff-base C=N from aldehyde + amine (also hydrazone and azine)",
        cap_e="O", cap_n="H2", hydrolysable=True, opening=2.2, detect=_detect_imine,
        examples=("COF-LZU1", "COF-300", "TAPB-PDA", "COF-42 (hydrazone)"),
    ),
    "ketoenamine": Linkage(
        "ketoenamine", "beta-ketoenamine from 1,3,5-triformylphloroglucinol (Tp) + amine",
        cap_e="OH", cap_n="H", hydrolysable=True, opening=3.2, detect=_detect_ketoenamine,
        examples=("TpPa-1", "TpBD", "DAAQ-TFP"),
    ),
    "boronate": Linkage(
        "boronate", "boronate ester (dioxaborole) from boronic acid + catechol",
        cap_e="OH", cap_n="H", hydrolysable=True, opening=3.6, detect=_detect_boronate,
        examples=("COF-5", "COF-10", "HHTP-DPB"),
    ),
    "triazine": Linkage(
        "triazine", "1,3,5-triazine from nitrile trimerisation (CTFs)",
        cap_e="H", cap_n="CN", hydrolysable=False, opening=0.0, detect=_detect_triazine,
        examples=("CTF-1", "CTF-2"), fallback_n="H",
    ),
}


def get_linkage(name: str) -> Linkage:
    if name not in LINKAGES:
        raise KeyError(f"Unknown linkage {name!r}; choose from {sorted(LINKAGES)}")
    return LINKAGES[name]


def find_linkages(atoms: Atoms | BondGraph, kinds: Iterable[str] | None = None) -> list[LinkageUnit]:
    """Find every linkage unit in a structure.

    >>> from frameflaw.build import model_cof
    >>> units = find_linkages(model_cof("imine"))
    >>> len(units), units[0].linkage
    (6, 'imine')
    """
    g = atoms if isinstance(atoms, BondGraph) else bond_graph(atoms)
    units: list[LinkageUnit] = []
    for name in kinds or LINKAGES:
        units += LINKAGES[name].detect(g)
    return units


def linkage_summary(units: Iterable[LinkageUnit]) -> dict[str, int]:
    counts: dict[str, int] = {}
    for u in units:
        counts[u.linkage] = counts.get(u.linkage, 0) + 1
    return counts


# --------------------------------------------------------------------------- terminal groups


def _unit(v: np.ndarray) -> np.ndarray:
    n = np.linalg.norm(v)
    return v / n if n > 1e-8 else v


def _rotate(v: np.ndarray, axis: np.ndarray, angle_deg: float) -> np.ndarray:
    """Rodrigues rotation of ``v`` about unit ``axis``."""
    a = np.radians(angle_deg)
    k = _unit(axis)
    return v * np.cos(a) + np.cross(k, v) * np.sin(a) + k * np.dot(k, v) * (1 - np.cos(a))


def _perp(v: np.ndarray) -> np.ndarray:
    trial = np.array([0.0, 0.0, 1.0]) if abs(_unit(v)[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    return _unit(np.cross(v, trial))


def _plane_normal(vectors: list[np.ndarray]) -> np.ndarray | None:
    vs = [v for v in vectors if np.linalg.norm(v) > 1e-6]
    for a in range(len(vs)):
        for b in range(a + 1, len(vs)):
            n = np.cross(vs[a], vs[b])
            if np.linalg.norm(n) > 0.1 * np.linalg.norm(vs[a]) * np.linalg.norm(vs[b]):
                return _unit(n)
    return None


def _clearance(points: np.ndarray, others: np.ndarray, cell=None, pbc=None) -> float:
    if len(others) == 0:
        return np.inf
    from ase.geometry import get_distances

    kw = {"cell": cell, "pbc": pbc} if pbc is not None and np.any(pbc) else {}
    _, d = get_distances(points, others, **kw)
    return float(d.min())


def cap_positions(
    host: Atoms,
    center: int,
    direction: np.ndarray,
    cap: str,
    neighbor_vectors: list[np.ndarray],
) -> list[tuple[str, np.ndarray]]:
    """Positions of the terminal group ``cap`` on ``host[center]``.

    ``direction`` points from ``center`` along the broken bond (towards the
    lost partner). ``neighbor_vectors`` are the bonds ``center`` keeps; they fix
    the local plane for the hydrogens of -OH and -NH2.
    """
    x = host.positions[center]
    el = host[center].symbol
    u = _unit(np.asarray(direction, float))
    normal = _plane_normal(neighbor_vectors + [u]) if neighbor_vectors else None
    if normal is None:
        normal = _perp(u)

    def pick(origin: np.ndarray, candidates: list[np.ndarray], length: float, skip: set[int]) -> np.ndarray:
        others = np.array([p for k, p in enumerate(host.positions) if k not in skip] + placed_pos)
        best, best_c = None, -1.0
        for c in candidates:
            p = origin + length * _unit(c)
            clear = _clearance(p.reshape(1, 3), others.reshape(-1, 3), host.cell, host.pbc)
            if clear > best_c:
                best, best_c = p, clear
        return best

    placed: list[tuple[str, np.ndarray]] = []
    placed_pos: list[np.ndarray] = []
    if cap == "H":
        placed.append(("H", x + BOND[(el, "H")] * u))
    elif cap == "O":
        placed.append(("O", x + BOND[(el, "=O")] * u))
    elif cap == "OH":
        o = x + BOND[(el, "O")] * u
        placed.append(("O", o))
        placed_pos.append(o)
        back = x - o
        cands = [_rotate(back, normal, a) for a in (109.5, -109.5)]
        placed.append(("H", pick(o, cands, BOND[("O", "H")], {center})))
    elif cap == "H2":
        if neighbor_vectors:
            ref = _unit(neighbor_vectors[0])
            cands = [_rotate(ref, normal, a) for a in (120.0, -120.0)]
        else:
            cands = [_rotate(u, normal, a) for a in (60.0, -60.0)]
        for c in cands:
            placed.append(("H", x + BOND[(el, "H")] * _unit(c)))
    elif cap == "CN":
        c = x + BOND[("C", "CN")] * u
        placed += [("C", c), ("N", c + BOND[("C#N",)] * u)]
    else:
        raise ValueError(f"Unknown terminal group {cap!r}")
    return placed


def cap_formula(cap: str) -> dict[str, int]:
    return {"H": {"H": 1}, "O": {"O": 1}, "OH": {"O": 1, "H": 1}, "H2": {"H": 2},
            "CN": {"C": 1, "N": 1}}[cap]
