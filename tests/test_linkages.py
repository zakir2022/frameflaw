import numpy as np
import pytest
from ase.build import molecule

from frameflaw.build import model_cof
from frameflaw.graph import bond_graph, min_nonbonded_distance
from frameflaw.linkages import LINKAGES, cap_positions, find_linkages, linkage_summary

from .conftest import LINKAGE_NAMES


@pytest.mark.parametrize("name", LINKAGE_NAMES)
def test_model_cofs_are_clean(name):
    cof = model_cof(name, layers=2)
    g = bond_graph(cof)
    assert min_nonbonded_distance(cof, g) > 1.8
    # every layer is one infinite sheet
    comps = g.components()
    assert len(comps) == 2 and all(g.is_periodic(c) for c in comps)


@pytest.mark.parametrize("name,count", [("imine", 6), ("ketoenamine", 6), ("boronate", 6), ("triazine", 2)])
def test_each_model_has_only_its_own_linkage(name, count):
    assert linkage_summary(find_linkages(model_cof(name))) == {name: count}


def test_boronate_unit_has_two_bonds_and_triazine_three():
    b = find_linkages(model_cof("boronate"))[0]
    t = find_linkages(model_cof("triazine"))[0]
    assert len(b.bonds) == 2 and {model_cof("boronate")[n].symbol for n in b.n_atoms} == {"O"}
    assert len(t.bonds) == 3 and len(t.atoms) == 6


def test_ketoenamine_records_keto_oxygen():
    cof = model_cof("ketoenamine")
    u = find_linkages(cof)[0]
    assert u.atoms and all(cof[o].symbol == "O" for o in u.atoms)


def test_molecules_have_no_framework_linkages():
    for name in ("H2O", "CH3CHO", "C6H6"):
        assert find_linkages(molecule(name)) == []


def test_linkage_rules_conserve_water():
    from frameflaw.linkages import cap_formula

    for link in LINKAGES.values():
        added = {}
        for cap in (link.cap_e, link.cap_n):
            for el, n in cap_formula(cap).items():
                added[el] = added.get(el, 0) + n
        if link.hydrolysable:
            assert added == {"O": 1, "H": 2}, link.name


def test_amine_cap_is_trigonal():
    from ase import Atoms

    host = Atoms("NC", positions=[(0, 0, 0), (1.4, 0, 0)])
    caps = cap_positions(host, 0, np.array([-1.0, 0, 0]), "H2", [np.array([1.4, 0, 0])])
    assert [s for s, _ in caps] == ["H", "H"]
    v = [p / np.linalg.norm(p) for _, p in caps]
    assert np.degrees(np.arccos(np.dot(v[0], v[1]))) == pytest.approx(120, abs=1)
