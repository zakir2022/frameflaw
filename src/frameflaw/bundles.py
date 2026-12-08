"""Ready-to-run DFT job bundles and collection of their results.

Two kinds of bundle are written with ``reticore.jobs`` (``pip install frameflaw[dft]``):

* :func:`defect_bundle`: pristine cell, every defect cell, every released
  monomer and every reference molecule (H2O, HCN) needed for the formation
  energies. :func:`collect_formation_energies` turns the finished bundle into a
  formation-energy table.
* :func:`site_bundle`: metalated defect pockets (and any reference sites) in
  every reaction state and spin state, plus the gas molecules needed for
  adsorption energies. :func:`collect_adsorption_energies` reads it back.

The bundle directory has ``submit.sh`` (SLURM/PBS array or local loop),
``run_one.sh``, ``manifest.json`` and one sub-directory per job. POTCARs or
pseudopotentials are not included; see the manual for the expected layout.
``code="atk"`` writes QuantumATK scripts (``atk.py``; LCAO PBE+U-D3, needs
reticore>=0.3) and needs no pseudopotential files.
"""

from __future__ import annotations

import csv
import json
from collections.abc import Iterable, Sequence
from pathlib import Path

from ase import Atoms

from .defects import Defect
from .energetics import balance, reference_molecule

#: Materials Project U values (eV, Dudarev) used for metal sites unless overridden.
HUBBARD_U = {"V": 3.25, "Cr": 3.7, "Mn": 3.9, "Fe": 5.3, "Co": 3.32, "Ni": 6.2, "Mo": 4.38, "W": 6.2}

#: Valence electrons of the recommended PAW_PBE POTCARs (H, B, C, N, O, Co, ...), used for NELECT.
ZVAL = {"H": 1, "B": 3, "C": 4, "N": 5, "O": 6, "F": 7, "S": 6, "Cl": 7, "Mn": 7, "Fe": 8, "Co": 9,
        "Ni": 10, "Cu": 11, "Zn": 12}

#: VASP settings for closed-shell framework and molecule cells (merged over reticore defaults).
CLOSED_SHELL_INCAR = {"ISPIN": 1, "NSW": 400, "EDIFFG": -0.03, "LCHARG": ".FALSE."}
CLOSED_SHELL_QE = {"system": {"nspin": 1}}


def _safe(name: str) -> str:
    return "".join(c if c.isalnum() or c in "-_." else "_" for c in name)


def defect_bundle(pristine: Atoms, defects: Sequence[Defect], root: str | Path, code: str = "vasp",
                  scheduler="slurm", structures: dict[str, Atoms] | None = None,
                  name: str = "frameflaw-defects", archive: bool = False, incar: dict | None = None,
                  kpts: tuple[int, int, int] | None = None, metadata: dict | None = None) -> Path:
    """Write a formation-energy bundle.

    ``structures`` optionally maps ``"pristine"``, defect labels and molecule
    formulas to pre-relaxed geometries (e.g. from an ML screen), which then
    replace the unrelaxed ones as DFT starting points.
    """
    from reticore.jobs import bundle, make_job

    root = Path(root)
    structures = structures or {}
    extra = dict(metadata or {})
    inc = CLOSED_SHELL_INCAR | (incar or {})
    kw = {"incar": inc, "input_data": CLOSED_SHELL_QE}
    if code == "atk":
        kw["spin"] = False  # closed-shell framework and molecule cells (QuantumATK)
    if kpts:
        kw["kpts"] = kpts
    jobs = [make_job(root, "pristine", structures.get("pristine", pristine), code,
                     metadata={"role": "pristine", **extra}, **kw)]
    molecules: dict[str, Atoms] = {}
    rows = []
    for d in defects:
        reaction = balance(pristine, d)
        for m in d.released:
            molecules.setdefault(m.get_chemical_formula(), m)
        for r in reaction.references:
            molecules.setdefault(r, reference_molecule(r))
        meta = {"role": "defect", "label": d.label, "kind": d.kind, "linkage": d.linkage,
                "multiplicity": d.multiplicity, "bonds_broken": d.n_bonds_broken,
                "references": reaction.references,
                "released": [m.get_chemical_formula() for m in d.released], "reaction": str(reaction),
                **extra}
        jobs.append(make_job(root, f"defect_{_safe(d.label)}", structures.get(d.label, d.atoms), code,
                             metadata=meta, **kw))
        rows.append(d.summary() | {"reaction": str(reaction)})
    for formula, m in molecules.items():
        mol = structures.get(f"molecule/{formula}", m)
        jobs.append(make_job(root, f"mol_{_safe(formula)}", mol, code,
                             metadata={"role": "molecule", "formula": formula, **extra},
                             **(kw | {"kpts": (1, 1, 1)})))
    out = bundle(jobs, root, scheduler=scheduler, name=name, archive=archive)
    (root / "defects.json").write_text(json.dumps(rows, indent=2))
    (root / "README.txt").write_text(_README.format(name=name, n=len(jobs), code=code))
    return out


def _energies(root: Path) -> tuple[list[dict], dict[str, dict]]:
    from reticore.jobs import collect

    rows = collect(root)
    manifest = json.loads((root / "manifest.json").read_text())
    meta = {j["name"]: j.get("metadata", {}) for j in manifest["jobs"]}
    return rows, meta


def collect_formation_energies(root: str | Path, dmu: dict[str, float] | None = None,
                               write: bool = True) -> list[dict]:
    """Formation energies from a finished :func:`defect_bundle` (writes ``formation_energies.csv``)."""
    root = Path(root)
    rows, meta = _energies(root)
    energy = {r["name"]: r.get("energy") for r in rows}
    status = {r["name"]: r.get("status") for r in rows}
    mol = {meta[n]["formula"]: energy[n] for n in energy if meta[n].get("role") == "molecule"}
    e_pristine = energy.get("pristine")
    dmu = dmu or {}
    out = []
    for name, m in meta.items():
        if m.get("role") != "defect":
            continue
        row = {k: m[k] for k in ("label", "kind", "linkage", "multiplicity", "bonds_broken", "reaction")}
        needed = [energy.get(name), e_pristine] + [mol.get(f) for f in m["released"]] + \
            [mol.get(r) for r in m["references"]]
        if any(v is None for v in needed):
            row.update(E_f_eV=None, E_f_per_bond_eV=None, status=status.get(name))
        else:
            e = energy[name] + sum(mol[f] for f in m["released"]) - e_pristine
            e -= sum(n * (mol[r] + dmu.get(r, 0.0)) for r, n in m["references"].items())
            row.update(E_f_eV=round(e, 4),
                       E_f_per_bond_eV=round(e / m["bonds_broken"], 4) if m["bonds_broken"] else None,
                       status=status.get(name))
        out.append(row)
    if write and out:
        _write_csv(root / "formation_energies.csv", out)
        (root / "formation_energies.json").write_text(json.dumps(out, indent=2))
    return out


# ---------------------------------------------------------------------- catalytic-site bundles


def site_bundle(models: Iterable, root: str | Path, code: str = "vasp", scheduler="slurm",
                name: str = "frameflaw-sites", gases: Iterable[str] = (), archive: bool = False,
                hubbard_u: dict[str, float] | None = None, all_spins: bool = True,
                incar: dict | None = None, metadata: dict | None = None,
                zval: dict[str, float] | None = None) -> Path:
    """Write every metalated model in every spin state, plus gas references.

    ``models`` are :class:`frameflaw.pockets.SiteModel` objects (or anything
    with ``name, atoms, metal, metal_index, state, charge, spin_options`` and
    a ``group`` string in ``summary()``).

    Charged cells get ``NELECT`` from ``zval`` (default :data:`ZVAL`, the
    standard PAW_PBE POTCARs); pass your own table if you use other POTCARs.
    """
    from reticore.adsorbates import template
    from reticore.jobs import bundle, make_job

    root = Path(root)
    u_table = HUBBARD_U | (hubbard_u or {})
    jobs = []
    extra = dict(metadata or {})
    for m in models:
        spins = (m.spin_options if all_spins else m.spin_options[:1]) or [None]
        ldau = {m.metal: (2, u_table[m.metal])} if m.metal in u_table else None
        group = m.name.rsplit("_", 1)[0]
        for u in spins:
            jname = f"{_safe(m.name)}_S{u}" if u is not None else _safe(m.name)
            meta = {"role": "site", "model": m.name, "group": group, "state": m.state, "metal": m.metal,
                    "charge": m.charge, "unpaired": u, **extra}
            jobs.append(make_job(root, jname, m.atoms, code, metadata=meta, metal_index=m.metal_index,
                                 unpaired=u, charge=m.charge, ldau=ldau, incar=incar,
                                 zval=(zval or ZVAL) if m.charge else None))
    for g in gases:
        try:
            mol = reference_molecule(g)
        except KeyError:
            mol = template(g).copy()
            mol.center(vacuum=6.0)
            mol.pbc = True
        closed = {"spin": False} if code == "atk" else {}
        jobs.append(make_job(root, f"gas_{_safe(g)}", mol, code, metadata={"role": "gas", "formula": g},
                             incar=CLOSED_SHELL_INCAR, input_data=CLOSED_SHELL_QE, kpts=(1, 1, 1), **closed))
    out = bundle(jobs, root, scheduler=scheduler, name=name, archive=archive)
    (root / "README.txt").write_text(_README.format(name=name, n=len(jobs), code=code))
    return out


def collect_adsorption_energies(root: str | Path, write: bool = True) -> list[dict]:
    """Lowest-energy spin state per model and ``E_ads = E(*X) - E(*) - E(X)`` per adsorbate."""
    root = Path(root)
    rows, meta = _energies(root)
    best: dict[str, dict] = {}
    gas = {}
    for r in rows:
        m = meta[r["name"]]
        if m.get("role") == "gas" and r.get("energy") is not None:
            gas[m["formula"]] = r["energy"]
        if m.get("role") != "site" or r.get("energy") is None:
            continue
        key = m["model"]
        if key not in best or r["energy"] < best[key]["energy"]:
            best[key] = {"model": key, "group": m["group"], "state": m["state"], "metal": m["metal"],
                         "energy": r["energy"], "ground_unpaired": m["unpaired"]}
    out = []
    clean = {v["group"]: v["energy"] for v in best.values() if v["state"] == "*"}
    for v in best.values():
        row = dict(v)
        ads = v["state"].lstrip("*")
        if ads and v["group"] in clean and ads in gas:
            row["E_ads_eV"] = round(v["energy"] - clean[v["group"]] - gas[ads], 4)
        out.append(row)
    if write and out:
        _write_csv(root / "adsorption_energies.csv", out)
    return out


def _write_csv(path: Path, rows: list[dict]) -> None:
    keys: list[str] = []
    for r in rows:
        keys += [k for k in r if k not in keys]
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(rows)


_README = """{name}: {n} {code} jobs written by FrameFlaw (via reticore.jobs).

1. Add pseudopotentials: for VASP, put a POTCAR in every job directory, e.g.
       for d in */; do (cd "$d" && cat_potcar POSCAR > POTCAR); done
   (any script that concatenates PAW_PBE POTCARs in POSCAR species order).
2. Edit the #SBATCH/#PBS lines and module loads at the top of submit.sh, or
   regenerate with a server TOML (see the manual, "Running on a cluster").
3. Submit:   sbatch submit.sh      (or: qsub submit.sh / bash submit.sh)
4. When everything has finished, copy the folder back and run
       frameflaw collect .
   which writes results.csv and formation_energies.csv (or adsorption_energies.csv).
"""
