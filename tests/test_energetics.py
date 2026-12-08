import numpy as np
import pytest
from ase.calculators.lj import LennardJones

from frameflaw.energetics import (
    Reaction,
    balance,
    compute_formation_energies,
    equilibrium_fraction,
    formation_energy,
)


def test_formation_energy_arithmetic(frameworks):
    fw = frameworks["imine"]
    d = fw.unique(fw.missing_linkers())[0]
    r = balance(fw.atoms, d)
    fe = formation_energy(d, r, e_defect=-10.0, e_pristine=-20.0, e_released=[-5.0], e_refs={"H2O": -14.0})
    assert fe.energy == pytest.approx(-10 - 5 + 20 + 28)
    assert fe.per_bond == pytest.approx(fe.energy / 2)
    shifted = formation_energy(d, r, -10.0, -20.0, [-5.0], {"H2O": -14.0}, dmu={"H2O": -0.5})
    assert shifted.energy == pytest.approx(fe.energy + 1.0)


def test_reaction_string():
    assert str(Reaction({"H2O": 2}, ["C6H8N2"])) == "pristine + 2 H2O -> defect + C6H8N2"
    assert str(Reaction({}, [])) == "pristine -> defect"


def test_equilibrium_fraction():
    p = equilibrium_fraction([0.0], [1], 300)
    assert p == pytest.approx([0.5, 0.5])
    p = equilibrium_fraction([2.0, 0.1], [4, 2], 400)
    assert p.sum() == pytest.approx(1) and p[0] > p[2] > p[1]


def test_ml_workflow_runs_with_any_calculator(frameworks):
    """Bookkeeping test with a cheap pair potential (energies are meaningless)."""
    fw = frameworks["triazine"]
    defects = fw.unique(fw.missing_nodes())
    calc = LennardJones(sigma=1.5, epsilon=0.01, rc=4.0)
    res, structs = compute_formation_energies(fw.atoms, defects, calc, steps=0)
    assert len(res) == 1 and np.isfinite(res[0].energy)
    assert {"pristine", defects[0].label, "molecule/C3H3N3", "molecule/HCN"} <= set(structs)


def test_relaxed_structures_can_be_written(frameworks, tmp_path):
    """Regression: structures must not keep a shared calculator from another cell."""
    from ase.io import write

    fw = frameworks["triazine"]
    defects = fw.enumerate(["missing_node", "missing_linker"])
    _, structs = compute_formation_energies(fw.atoms, defects, LennardJones(sigma=1.5, epsilon=0.01, rc=4.0),
                                            steps=2)
    for k, a in structs.items():
        write(tmp_path / f"{k.replace('/', '_')}.extxyz", a)


def test_committee_flags_disagreement(frameworks):
    from frameflaw.energetics import committee_formation_energies

    fw = frameworks["triazine"]
    defects = fw.unique(fw.missing_nodes())
    calcs = {"lj_a": LennardJones(sigma=1.5, epsilon=0.01, rc=4.0),
             "lj_b": LennardJones(sigma=1.5, epsilon=0.05, rc=4.0)}
    summary, per_model = committee_formation_energies(fw.atoms, defects, calcs, threshold=0.0, steps=0)
    c = summary[0]
    assert set(per_model) == {"lj_a", "lj_b"} and set(c.values) == {"lj_a", "lj_b"}
    assert c.mean == pytest.approx(np.mean(list(c.values.values())))
    assert c.std > 0 and c.flagged
    assert c.as_dict()["flag_for_dft"] is True
    same, _ = committee_formation_energies(fw.atoms, defects, {"a": calcs["lj_a"], "b": calcs["lj_a"]},
                                           steps=0)
    assert same[0].std == pytest.approx(0, abs=1e-9) and not same[0].flagged
    with pytest.raises(ValueError):
        committee_formation_energies(fw.atoms, defects, {"a": calcs["lj_a"]})


def test_unknown_names_go_to_shared_registry(monkeypatch):
    from frameflaw import energetics

    with pytest.raises((ValueError, KeyError)):
        energetics.get_calculator("no-such-potential")
    pytest.importorskip("reticore.ml.potentials")
    import reticore.ml.potentials as reg

    monkeypatch.setattr(reg, "get_calculator", lambda name, **kw: ("shared", name))
    assert energetics.get_calculator("orb-v3") == ("shared", "orb-v3")
