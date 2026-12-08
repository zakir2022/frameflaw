"""Write the DFT formation-energy bundles from an ML screen (``examples/ml_screen.py``).

One bundle per COF, each holding the pristine cell, every symmetry-unique defect and
every released monomer / reference molecule, all starting from the MACE-MP-relaxed
geometries. A top-level ``submit_all.sh`` submits them all.

    python examples/make_dft_bundles.py ml_screen --out bundles/formation_energies_dft \
        --scheduler server.toml
"""

from __future__ import annotations

import argparse
import json
import warnings
from pathlib import Path

from ase.build import molecule
from ase.io import read

from frameflaw.bundles import defect_bundle
from frameflaw.defects import Framework
from frameflaw.energetics import reference_molecule

warnings.filterwarnings("ignore", category=UserWarning)

ap = argparse.ArgumentParser()
ap.add_argument("screen", type=Path)
ap.add_argument("--out", type=Path, default=Path("formation_energies_dft"))
ap.add_argument("--code", default="vasp")
ap.add_argument("--scheduler", default="slurm")
ap.add_argument("--kinds", default="hydrolysis,missing_linker,missing_node")
ap.add_argument("--stacking", default="slip_ab", help="comma list of stacking shifts to include, or ''")
args = ap.parse_args()

summary = {}
for cof_dir in sorted(p for p in args.screen.iterdir() if (p / "pristine.extxyz").exists()):
    cof = cof_dir.name
    pristine = read(cof_dir / "pristine.extxyz")
    pristine.calc = None
    cell = pristine.cell.array.copy()
    cell[2] /= 2
    pristine.info["primitive_cell"] = cell.tolist()
    fw = Framework(pristine, symprec=0.05)
    defects = fw.enumerate(args.kinds.split(","))
    if args.stacking:
        shifts = fw.stacking_shifts()
        defects += fw.unique(fw.stacking_faults({k: shifts[k] for k in args.stacking.split(",")}))
    structures = {"pristine": pristine}
    for d in defects:
        f = cof_dir / f"{d.label}.extxyz"
        if f.exists():
            a = read(f)
            a.calc = None
            structures[d.label] = a
        for m in d.released:
            f = cof_dir / f"molecule_{m.get_chemical_formula()}.extxyz"
            if f.exists():
                structures[f"molecule/{m.get_chemical_formula()}"] = read(f)
    for ref in ("H2O", "HCN"):
        f = cof_dir / f"molecule_{ref}.extxyz"
        formula = molecule(ref).get_chemical_formula()
        g = cof_dir / f"molecule_{formula}.extxyz"
        src = f if f.exists() else g if g.exists() else None
        structures[f"molecule/{ref}"] = read(src) if src else reference_molecule(ref)
    root = defect_bundle(pristine, defects, args.out / cof, code=args.code, scheduler=args.scheduler,
                         structures=structures, name=f"frameflaw-{cof}",
                         metadata={"cof": cof, "start": "MACE-MP-0 medium + D3 relaxed"})
    njobs = len(json.loads((root / "manifest.json").read_text())["jobs"])
    summary[cof] = {"jobs": njobs, "defects": [d.label for d in defects],
                    "ml_relaxed": sorted(k for k in structures)}
    print(f"{cof:12s} {njobs:3d} jobs -> {root}")

(args.out / "bundles.json").write_text(json.dumps(summary, indent=2))
lines = ["#!/bin/bash", "# Submit every formation-energy bundle", "set -e"]
lines += [f"(cd {cof} && sbatch submit.sh)" for cof in summary]
(args.out / "submit_all.sh").write_text("\n".join(lines) + "\n")
(args.out / "submit_all.sh").chmod(0o755)
print(f"total {sum(v['jobs'] for v in summary.values())} jobs")
