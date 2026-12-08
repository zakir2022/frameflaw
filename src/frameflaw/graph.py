"""Periodic bond graph used by every other module.

The graph stores, for each bond, the lattice image offset of the partner, so
fragments that cross the cell boundary can be unwrapped into whole molecules.
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable
from dataclasses import dataclass

import numpy as np
from ase import Atoms
from ase.neighborlist import NeighborList, natural_cutoffs


@dataclass
class BondGraph:
    """Adjacency with image offsets: ``nbrs[i] = [(j, offset), ...]``."""

    atoms: Atoms
    nbrs: list[list[tuple[int, tuple[int, int, int]]]]

    def neighbors(self, i: int) -> list[int]:
        return [j for j, _ in self.nbrs[i]]

    def degree(self, i: int) -> int:
        return len(self.nbrs[i])

    def symbols(self, i: int) -> list[str]:
        return [self.atoms[j].symbol for j in self.neighbors(i)]

    def bonded(self, i: int, j: int) -> bool:
        return any(k == j for k, _ in self.nbrs[i])

    def vector(self, i: int, j: int) -> np.ndarray:
        """Minimum-image-consistent bond vector from ``i`` to bonded ``j``."""
        for k, off in self.nbrs[i]:
            if k == j:
                return self.atoms.positions[j] + np.dot(off, self.atoms.cell) - self.atoms.positions[i]
        raise ValueError(f"atoms {i} and {j} are not bonded")

    def components(self, cut: Iterable[tuple[int, int]] = (), within: Iterable[int] | None = None) -> list[list[int]]:
        """Connected components after removing the bonds in ``cut``.

        ``within`` restricts the search to a subset of atoms.
        """
        cutset = {frozenset(b) for b in cut}
        allowed = set(range(len(self.atoms))) if within is None else set(within)
        seen: set[int] = set()
        out = []
        for start in sorted(allowed):
            if start in seen:
                continue
            comp, queue = [], deque([start])
            seen.add(start)
            while queue:
                i = queue.popleft()
                comp.append(i)
                for j, _ in self.nbrs[i]:
                    if j in seen or j not in allowed or frozenset((i, j)) in cutset:
                        continue
                    seen.add(j)
                    queue.append(j)
            out.append(sorted(comp))
        return out

    def unwrapped_positions(self, indices: Iterable[int]) -> np.ndarray:
        """Cartesian positions of a connected fragment with periodic jumps removed."""
        idx = list(indices)
        members = set(idx)
        pos = {idx[0]: self.atoms.positions[idx[0]].copy()}
        queue = deque([idx[0]])
        while queue:
            i = queue.popleft()
            for j, _ in self.nbrs[i]:
                if j in members and j not in pos:
                    pos[j] = pos[i] + self.vector(i, j)
                    queue.append(j)
        # disconnected leftovers (should not happen for a real fragment)
        for i in idx:
            pos.setdefault(i, self.atoms.positions[i].copy())
        return np.array([pos[i] for i in idx])

    def is_periodic(self, component: Iterable[int]) -> bool:
        """True if the fragment connects to its own periodic image (infinite chain/sheet)."""
        members = set(component)
        start = next(iter(members))
        img = {start: (0, 0, 0)}
        queue = deque([start])
        while queue:
            i = queue.popleft()
            for j, off in self.nbrs[i]:
                if j not in members:
                    continue
                o = tuple(a + b for a, b in zip(img[i], off))
                if j not in img:
                    img[j] = o
                    queue.append(j)
                elif img[j] != o:
                    return True
        return False

    def shells(self, start: Iterable[int], depth: int, blocked: Iterable[int] = ()) -> dict[int, int]:
        """Graph distance (0..depth) from the ``start`` atoms, not passing ``blocked``."""
        blocked = set(blocked)
        dist = {i: 0 for i in start}
        queue = deque(dist)
        while queue:
            i = queue.popleft()
            if dist[i] == depth:
                continue
            for j, _ in self.nbrs[i]:
                if j not in dist and j not in blocked:
                    dist[j] = dist[i] + 1
                    queue.append(j)
        return dist


def bond_graph(atoms: Atoms, mult: float = 1.15) -> BondGraph:
    """Build the bond graph from covalent radii (``natural_cutoffs * mult``)."""
    nl = NeighborList(natural_cutoffs(atoms, mult=mult), self_interaction=False, bothways=True,
                      skin=0.0)
    nl.update(atoms)
    nbrs = []
    for i in range(len(atoms)):
        idx, offs = nl.get_neighbors(i)
        nbrs.append([(int(j), tuple(int(x) for x in o)) for j, o in zip(idx, offs)])
    return BondGraph(atoms, nbrs)


def mic_vector(atoms: Atoms, p: np.ndarray, q: np.ndarray) -> np.ndarray:
    """Minimum-image vector from point ``p`` to point ``q``."""
    from ase.geometry import find_mic

    d = np.asarray(q, float) - np.asarray(p, float)
    if atoms.pbc.any():
        d, _ = find_mic(d.reshape(1, 3), atoms.cell, atoms.pbc)
        return d[0]
    return d


def min_nonbonded_distance(atoms: Atoms, graph: BondGraph | None = None, skip_13: bool = True) -> float:
    """Shortest distance between atoms that are not bonded (nor 1-3 neighbours).

    A quick sanity check for generated defect geometries: values below about
    1.5 A (or 1.2 A when H is involved) mean the starting structure clashes.
    """
    g = graph or bond_graph(atoms)
    d = atoms.get_all_distances(mic=atoms.pbc.any())
    np.fill_diagonal(d, np.inf)
    for i in range(len(atoms)):
        close = set(g.neighbors(i))
        if skip_13:
            for j in list(close):
                close.update(g.neighbors(j))
        for j in close:
            d[i, j] = np.inf
    return float(d.min()) if len(atoms) > 1 else float("inf")
