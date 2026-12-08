"""Idealised model COFs for tutorials, tests and method development.

Four 2D hexagonal (hcb) COFs, one per linkage family, built from standard bond
lengths with every atom in the layer plane:

===============  ===============================================  ==============  ======
Name             Monomers                                         Linkage         a (A)
===============  ===============================================  ==============  ======
``imine``        1,3,5-triformylbenzene + p-phenylenediamine      imine           24.1
``ketoenamine``  Tp (triformylphloroglucinol) + PDA (TpPa-1)      ketoenamine     24.1
``boronate``     benzenetriboronic acid + tetrahydroxybenzene     boronate ester  21.9
``triazine``     1,4-dicyanobenzene (CTF-1)                       triazine        14.6
===============  ===============================================  ==============  ======

The geometries are chemically correct but idealised (linear C-C=N-C arms,
eclipsed AA stacking), so relax them with an ML potential or DFT before
quoting energies. For production work start from experimental or curated
CIFs (e.g. CURATED COFs, CoRE COF); every FrameFlaw function accepts any
structure that :func:`frameflaw.find_linkages` understands.
"""

from __future__ import annotations

import numpy as np
from ase import Atoms

S3 = np.sqrt(3.0)

# Local coordinates (along arm, perpendicular) of one node arm / one linker.
# Node pieces are given for the arm pointing along +x; perp = +90 deg rotation.
_RING_BETWEEN = [("C", 0.70, 1.212), ("H", 1.24, 2.148)]  # ring C at +60 deg and its H

_NODE = {
    "imine": [("C", 1.40, 0.0), *_RING_BETWEEN, ("C", 2.87, 0.0), ("H", 2.87, -1.09)],
    "ketoenamine": [("C", 1.40, 0.0), ("C", 0.70, 1.212), ("O", 1.325, 2.295),
                    ("C", 2.80, 0.0), ("H", 2.80, -1.09)],
    "boronate": [("C", 1.40, 0.0), *_RING_BETWEEN, ("B", 2.96, 0.0)],
    "triazine": [("C", 1.34, 0.0), ("N", 0.67, 1.160)],
}

# Linkers, centred on the edge midpoint, axis from node A to node B.
_PDA = [("C", -1.40, 0.0), ("C", 1.40, 0.0),
        ("C", -0.70, 1.212), ("C", 0.70, 1.212), ("C", -0.70, -1.212), ("C", 0.70, -1.212),
        ("H", -1.24, 2.148), ("H", 1.24, 2.148), ("H", -1.24, -2.148), ("H", 1.24, -2.148)]
_LINKER = {
    "imine": _PDA + [("N", -2.82, 0.0), ("N", 2.82, 0.0)],
    "ketoenamine": _PDA + [("N", -2.82, 0.0), ("N", 2.82, 0.0),
                           ("H", -2.82, 1.01), ("H", 2.82, -1.01)],
    "boronate": [("C", -1.212, 0.70), ("C", -1.212, -0.70), ("C", 1.212, 0.70), ("C", 1.212, -0.70),
                 ("C", 0.0, 1.40), ("C", 0.0, -1.40), ("H", 0.0, 2.48), ("H", 0.0, -2.48),
                 ("O", -2.541, 1.133), ("O", -2.541, -1.133), ("O", 2.541, 1.133), ("O", 2.541, -1.133)],
    "triazine": _PDA,
}

# Node centre to linker centre distance (A) = half the node-node edge.
_HALF_EDGE = {"imine": 4.15 + 2.82, "ketoenamine": 4.15 + 2.82, "boronate": 2.96 + 3.364,
              "triazine": 1.34 + 1.48 + 1.40}
_INTERLAYER = {"imine": 3.6, "ketoenamine": 3.5, "boronate": 3.4, "triazine": 3.5}

MONOMERS = {
    "imine": ("1,3,5-triformylbenzene", "p-phenylenediamine"),
    "ketoenamine": ("1,3,5-triformylphloroglucinol", "p-phenylenediamine"),
    "boronate": ("benzene-1,3,5-triboronic acid", "1,2,4,5-tetrahydroxybenzene"),
    "triazine": ("1,4-dicyanobenzene", "1,4-dicyanobenzene"),
}


def _place(pieces, centre, axis):
    perp = np.array([-axis[1], axis[0], 0.0])
    return [(s, centre + x * axis + y * perp) for s, x, y in pieces]


def model_cof(linkage: str, layers: int = 1, interlayer: float | None = None,
              vacuum: float | None = None) -> Atoms:
    """Build an idealised hcb COF layer stack for ``linkage``.

    ``layers`` AA-stacked layers go in the cell along c. With ``vacuum`` a
    single layer is isolated by that much empty space instead (monolayer
    model).

    >>> cof = model_cof("triazine")
    >>> cof.get_chemical_formula()
    'C24H12N6'
    """
    if linkage not in _NODE:
        raise KeyError(f"Unknown model COF {linkage!r}; choose from {sorted(_NODE)}")
    a = 2 * S3 * _HALF_EDGE[linkage]
    dz = interlayer or _INTERLAYER[linkage]
    c = vacuum if vacuum else dz * layers
    a1 = np.array([a, 0.0, 0.0])
    a2 = np.array([-a / 2, a * S3 / 2, 0.0])
    node_a = a1 / 3 + 2 * a2 / 3
    node_b = 2 * a1 / 3 + a2 / 3
    edges = [node_b - node_a, node_b + a2 - node_a, node_b - a1 - node_a]
    dirs = [e / np.linalg.norm(e) for e in edges]

    sites: list[tuple[str, np.ndarray]] = []
    for d in dirs:
        sites += _place(_NODE[linkage], node_a, d)
        sites += _place(_NODE[linkage], node_b, -d)
        sites += _place(_LINKER[linkage], node_a + _HALF_EDGE[linkage] * d, d)
    symbols = [s for s, _ in sites]
    pos = np.array([p for _, p in sites])
    layer = Atoms(symbols, positions=pos, cell=[a1, a2, [0, 0, c]], pbc=True)
    layer.wrap()
    if vacuum:
        layer.positions[:, 2] = c / 2
        layer.info["model"] = f"{linkage} model COF monolayer"
        return layer
    out = layer.copy()
    for k in range(1, layers):
        nxt = layer.copy()
        nxt.positions[:, 2] += k * dz
        out += nxt
    out.cell = [a1, a2, [0, 0, c]]
    out.info["model"] = f"{linkage} model COF, {layers} AA layer(s)"
    out.info["primitive_cell"] = np.array(out.cell).tolist()
    out.info["interlayer"] = dz
    return out


def supercell(atoms: Atoms, reps: tuple[int, int, int]) -> Atoms:
    """``atoms.repeat(reps)``, remembering the primitive cell for stacking shifts."""
    prim = atoms.info.get("primitive_cell", np.array(atoms.cell).tolist())
    out = atoms.repeat(reps)
    out.info.update(atoms.info)
    out.info["primitive_cell"] = prim
    out.info["supercell"] = list(reps)
    return out
