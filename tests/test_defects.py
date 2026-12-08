from collections import Counter

import numpy as np
import pytest

from frameflaw.build import model_cof, supercell
from frameflaw.defects import Framework, enumerate_defects, random_defects
from frameflaw.energetics import balance
from frameflaw.graph import bond_graph, min_nonbonded_distance

from .conftest import LINKAGE_NAMES


def test_blocks_and_roles(frameworks):
    fw = frameworks["imine"]
    roles = Counter((b.role, b.side, b.formula) for b in fw.blocks)
    assert roles == {("node", "e", "C9H6"): 4, ("linker", "n", "C6H4N2"): 6}
    assert len(fw.layers) == 2


@pytest.mark.parametrize("name", LINKAGE_NAMES)
def test_every_defect_balances_and_is_sane(frameworks, name):
    fw = frameworks[name]
    kinds = ["hydrolysis", "missing_linker", "missing_node", "stacking_fault"]
    defects = fw.enumerate(kinds)
    assert defects
    for d in defects:
        r = balance(fw.atoms, d)
        # hydrolysable linkages balance with water only, triazines with HCN
        assert set(r.references) <= ({"H2O"} if name != "triazine" else {"HCN", "H2"})
        assert min_nonbonded_distance(d.atoms) > 1.1, d.label
        for m in d.released:
            assert min_nonbonded_distance(m) > 1.4
            assert len(bond_graph(m).components()) == 1


def test_symmetry_reduction_counts(frameworks):
    fw = frameworks["imine"]
    # 12 imine bonds, 6 linkers and 4 nodes in the two-layer cell, each one orbit
    got = {d.label: d.multiplicity for d in fw.enumerate(["hydrolysis", "missing_linker", "missing_node"])}
    assert got == {"hydrolysis-01": 12, "missing_linker-n-01": 6, "missing_node-e-01": 4}


def test_reduction_total_equals_candidate_count(frameworks):
    for fw in frameworks.values():
        specs = fw.candidates(["hydrolysis", "missing_linker", "missing_node"])
        assert sum(m for _, m in fw.reduce(specs)) == len(specs)


def test_missing_linker_imine_chemistry(frameworks):
    fw = frameworks["imine"]
    d = fw.unique(fw.missing_linkers())[0]
    assert [m.get_chemical_formula() for m in d.released] == ["C6H8N2"]  # p-phenylenediamine
    assert str(balance(fw.atoms, d)) == "pristine + 2 H2O -> defect + C6H8N2"
    added = Counter(d.atoms[i].symbol for i in d.added)
    assert added == {"O": 2}  # two aldehydes left on the nodes


def test_missing_node_boronate_releases_boronic_acid(frameworks):
    fw = frameworks["boronate"]
    d = fw.unique(fw.missing_nodes())[0]
    assert [m.get_chemical_formula() for m in d.released] == ["C6H9B3O6"]  # B(OH)2 x 3
    assert str(balance(fw.atoms, d)) == "pristine + 6 H2O -> defect + C6H9B3O6"


def test_hydrolysis_opens_the_bond(frameworks):
    fw = frameworks["imine"]
    spec = fw.hydrolysis()[0]
    d = fw.build(spec)
    (e, n), = spec.cut
    dist = d.atoms.get_distance(d.index_map[e], d.index_map[n], mic=True)
    assert dist > 3.0
    assert d.n_bonds_broken == 1 and not d.released


def test_triazine_is_not_hydrolysed(frameworks):
    assert frameworks["triazine"].hydrolysis() == []


def test_triazine_missing_node_falls_back_when_nitriles_clash(frameworks):
    fw = frameworks["triazine"]
    d = fw.unique(fw.missing_nodes())[0]
    # three nitriles would meet in the middle of the small hole: one stays, two become C-H
    assert Counter(d.atoms[i].symbol for i in d.added) == {"C": 1, "N": 1, "H": 2}
    assert str(balance(fw.atoms, d)) == "pristine + HCN + 2 H2 -> defect + C3H3N3"
    assert min_nonbonded_distance(d.atoms) > 1.5


def test_triazine_missing_linker_leaves_nitrile_monomer(frameworks):
    fw = frameworks["triazine"]
    d = fw.unique(fw.missing_linkers())[0]
    assert [m.get_chemical_formula() for m in d.released] == ["C8H4N2"]


def test_stacking_fault_shifts_one_layer(frameworks):
    fw = frameworks["imine"]
    d = next(x for x in fw.enumerate(["stacking_fault"]) if x.label.startswith("stacking_fault-slip_a"))
    shift = d.atoms.positions - fw.atoms.positions
    moved = np.linalg.norm(shift, axis=1) > 1e-6
    assert moved.sum() == len(fw.atoms) // 2
    assert d.multiplicity == 2


def test_stacking_fault_needs_two_layers():
    with pytest.raises(ValueError):
        Framework(model_cof("imine")).stacking_faults()


def test_edges_leave_ribbons():
    fw = Framework(supercell(model_cof("imine"), (2, 1, 1)))
    edges = fw.unique(fw.edges(axis=0, width=0.5))
    assert edges
    for d in edges:
        g = bond_graph(d.atoms)
        assert all(g.is_periodic(c) for c in g.components())
        assert str(balance(fw.atoms, d)).startswith("pristine + ")


def test_narrow_edge_stripe_warns():
    fw = Framework(model_cof("imine"))
    with pytest.warns(UserWarning, match="ribbons will interact"):
        fw.edges(axis=0, width=0.3)


def test_random_defects_do_not_overlap():
    fw = Framework(supercell(model_cof("imine"), (2, 2, 1)))
    d = random_defects(fw, fw.missing_linkers(), 3, seed=3)
    assert len(d.released) == 3
    assert str(balance(fw.atoms, d)) == "pristine + 6 H2O -> defect + C6H8N2 + C6H8N2 + C6H8N2"


def test_enumerate_defects_shortcut():
    cof = supercell(model_cof("ketoenamine"), (1, 1, 2))
    labels = [d.label for d in enumerate_defects(cof, ["missing_node"])]
    assert labels == ["missing_node-e-01"]


def test_no_linkage_raises():
    from ase.build import bulk

    with pytest.raises(ValueError):
        Framework(bulk("Cu"))
