import numpy as np
import pytest
from ase import Atoms

from frameflaw.pockets import Pocket, find_defect_pockets, metalate


def catechol_box():
    """Planar catechol, the pocket a hydrolysed boronate ester leaves behind."""
    from ase.build import molecule

    ring = molecule("C6H6")
    ring.center(vacuum=8)
    ring.pbc = True
    # replace two neighbouring H by OH
    hs = [a.index for a in ring if a.symbol == "H"][:2]
    c_of = {h: min((c for c in range(len(ring)) if ring[c].symbol == "C"),
                   key=lambda c: ring.get_distance(c, h)) for h in hs}
    out = ring.copy()
    for h in hs:
        c = c_of[h]
        v = ring.positions[h] - ring.positions[c]
        v /= np.linalg.norm(v)
        out.positions[h] = ring.positions[c] + 1.36 * v
        out[h].symbol = "O"
        perp = np.cross([0, 0, 1], v)
        out.append("H")
        out.positions[-1] = out.positions[h] + 0.97 * (0.33 * v + 0.94 * perp * (1 if h == hs[0] else -1))
    return out


def test_catechol_pocket_found_and_deprotonated():
    atoms = catechol_box()
    pockets = find_defect_pockets(atoms)
    o2 = [p for p in pockets if p.kind == "O2"]
    assert o2, [p.kind for p in pockets]
    p = o2[0]
    assert len(p.acidic_h) == 2
    m, mi, charge = metalate(atoms, p, "Co", 2)
    assert m[mi].symbol == "Co" and charge == 0
    assert len(m) == len(atoms) - 1
    d = m.get_distances(mi, [i for i in range(len(m)) if m[i].symbol == "O"], mic=True)
    assert d.min() == pytest.approx(2.0, abs=0.15)


def test_pocket_dict_roundtrip():
    p = Pocket("N1O1", np.zeros(3), (1, 2), np.array([0, 0, 1.0]), (3,))
    assert p.to_dict()["donors"] == [1, 2]


def test_site_models_with_reticore(frameworks):
    pytest.importorskip("reticore")
    from frameflaw.pockets import build_site_models

    atoms = catechol_box()
    p = [x for x in find_defect_pockets(atoms) if x.kind == "O2"][:1]
    models = build_site_models(atoms, p, ["Co"], "CO2_cycloaddition")
    assert [m.state for m in models] == ["*", "*epoxide", "*CO2"]
    assert models[0].spin_options == [3, 1]


def test_plain_atoms_without_donors():
    assert find_defect_pockets(Atoms("C2", positions=[(0, 0, 0), (1.3, 0, 0)], cell=[10] * 3, pbc=True)) == []
