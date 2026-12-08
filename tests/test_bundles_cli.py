import json

import pytest

from frameflaw.build import model_cof, supercell
from frameflaw.cli import main


def test_cli_info_and_enumerate(tmp_path, capsys):
    cif = tmp_path / "cof.cif"
    assert main(["model", "imine", "-o", str(cif), "--layers", "2"]) == 0
    assert main(["info", str(cif)]) == 0
    info = json.loads(capsys.readouterr().out.split("\n", 1)[1])
    assert info["linkages"] == {"imine": 12}
    out = tmp_path / "defects"
    assert main(["enumerate", str(cif), "-o", str(out), "--kinds", "missing_linker"]) == 0
    assert (out / "missing_linker-n-01.cif").exists()
    assert json.loads((out / "defects.json").read_text())[0]["multiplicity"] == 6


def test_cli_pxrd(tmp_path, capsys):
    cif = tmp_path / "ctf.cif"
    main(["model", "triazine", "-o", str(cif)])
    assert main(["pxrd", str(cif), "--peaks", "1"]) == 0
    assert "(1, 0, 0)" in capsys.readouterr().out


def test_defect_bundle_and_collect(tmp_path, frameworks):
    pytest.importorskip("reticore")
    from frameflaw.bundles import collect_formation_energies, defect_bundle

    fw = frameworks["imine"]
    defects = fw.unique(fw.missing_linkers())
    root = defect_bundle(fw.atoms, defects, tmp_path / "b", code="vasp", scheduler="local")
    manifest = json.loads((root / "manifest.json").read_text())
    names = sorted(j["name"] for j in manifest["jobs"])
    assert names == ["defect_missing_linker-n-01", "mol_C6H8N2", "mol_H2O", "pristine"]
    assert "ISPIN = 1" in (root / "pristine" / "INCAR").read_text()
    assert (root / "mol_H2O" / "KPOINTS").read_text().split("\n")[3].split() == ["1", "1", "1"]
    # nothing has run yet: energies are missing but the table is still produced
    rows = collect_formation_energies(root)
    assert rows[0]["E_f_eV"] is None


def test_site_bundle(tmp_path):
    pytest.importorskip("reticore")
    from frameflaw.bundles import site_bundle
    from frameflaw.pockets import build_site_models, find_defect_pockets

    from .test_pockets import catechol_box

    atoms = catechol_box()
    p = [x for x in find_defect_pockets(atoms) if x.kind == "O2"][:1]
    models = build_site_models(atoms, p, ["Co"], "CO2_cycloaddition")
    root = site_bundle(models, tmp_path / "s", gases=["CO2", "epoxide"], scheduler="local")
    manifest = json.loads((root / "manifest.json").read_text())
    assert len(manifest["jobs"]) == 3 * 2 + 2  # 3 states x 2 spins + 2 gases
    incar = (root / "pocket00_O2_Co_clean_S3" / "INCAR").read_text()
    assert "NUPDOWN = 3" in incar and "LDAU" in incar


def test_model_supercell_info():
    s = supercell(model_cof("boronate"), (2, 1, 1))
    assert s.info["supercell"] == [2, 1, 1] and len(s.info["primitive_cell"]) == 3


def test_charged_site_gets_nelect(tmp_path):
    pytest.importorskip("reticore")
    from frameflaw.bundles import site_bundle
    from frameflaw.defects import Framework
    from frameflaw.pockets import build_site_models, find_defect_pockets, unique_pockets

    fw = Framework(supercell(model_cof("ketoenamine"), (1, 1, 2)))
    d = fw.unique(fw.missing_linkers())[0]
    p = unique_pockets(d.atoms, find_defect_pockets(d))[:1]
    models = build_site_models(d.atoms, p, ["Co"], "CO2_cycloaddition")[:1]
    assert models[0].charge == 1
    root = site_bundle(models, tmp_path / "s", scheduler="local")
    incar = next(root.glob("*_S3")).joinpath("INCAR").read_text()
    assert "NELECT" in incar


def test_bundles_quantumatk(tmp_path, frameworks):
    calc = pytest.importorskip("reticore.calc")
    if "atk" not in getattr(calc, "WRITERS", {}):
        pytest.skip("reticore<0.3 has no QuantumATK writer")
    from frameflaw.bundles import defect_bundle, site_bundle
    from frameflaw.pockets import build_site_models, find_defect_pockets

    from .test_pockets import catechol_box

    fw = frameworks["imine"]
    defects = fw.unique(fw.missing_linkers())
    root = defect_bundle(fw.atoms, defects, tmp_path / "b", code="atk", scheduler="local")
    text = (root / "pristine" / "atk.py").read_text()
    assert "'spin': False" in text
    assert "'task': 'relax'" in text
    atoms = catechol_box()
    p = [x for x in find_defect_pockets(atoms) if x.kind == "O2"][:1]
    models = build_site_models(atoms, p, ["Co"], "CO2_cycloaddition")
    root = site_bundle(models, tmp_path / "s", code="atk", gases=["CO2"], scheduler="local")
    site = (root / "pocket00_O2_Co_clean_S3" / "atk.py").read_text()
    assert "'hubbard': {'Co': 3.32}" in site and "'unpaired': 3" in site
    assert "'spin': False" in (root / "gas_CO2" / "atk.py").read_text()


def test_cli_energies_committee(tmp_path, capsys, monkeypatch):
    import json

    from ase.calculators.lj import LennardJones

    from frameflaw import energetics

    eps = {"lj-a": 0.01, "lj-b": 0.05}
    monkeypatch.setattr(energetics, "get_calculator",
                        lambda n: LennardJones(sigma=1.5, epsilon=eps[n], rc=4.0))

    cif = tmp_path / "m.cif"
    main(["model", "triazine", "-o", str(cif), "--layers", "2"])
    out = tmp_path / "c"
    assert main(["energies", str(cif), "--kinds", "missing_node", "--committee", "lj-a,lj-b",
                 "--std-threshold", "0", "--steps", "0", "--fmax", "1e6", "-o", str(out)]) == 0
    data = json.loads((out / "formation_energies_committee.json").read_text())
    assert data["potentials"] == ["lj-a", "lj-b"] and data["defects"]
    assert all(d["flag_for_dft"] for d in data["defects"])
    assert set(data["per_potential"]) == {"lj-a", "lj-b"}
    with pytest.raises(SystemExit):
        main(["energies", str(cif), "--committee", "lj-a,lj-a", "-o", str(out)])
    assert "flagged for DFT" in capsys.readouterr().out
