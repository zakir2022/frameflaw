"""ML-potential screen of hydrolysis, missing-linker, missing-node and stacking-fault defects.

Relaxes the pristine model COF first, builds every symmetry-unique defect on
the relaxed cell, relaxes each defect plus the released monomers and water /
HCN references, and writes formation energies and relaxed structures.

    python examples/ml_screen.py imine ketoenamine boronate triazine --out ml_screen

Runs on a laptop CPU with MACE-MP-0 (about 10-20 min per COF).
"""
import argparse
import json
from pathlib import Path

from ase.io import write

from frameflaw.build import model_cof, supercell
from frameflaw.defects import Framework
from frameflaw.energetics import compute_formation_energies, get_calculator, relax_framework

ap = argparse.ArgumentParser()
ap.add_argument("cofs", nargs="+")
ap.add_argument("--out", default="ml_screen")
ap.add_argument("--model", default="medium")
ap.add_argument("--fmax", type=float, default=0.05)
ap.add_argument("--optimizer", default="LBFGS")
ap.add_argument("--symprec", type=float, default=0.3)
ap.add_argument("--dtype", default="float64")
ap.add_argument("--steps", type=int, default=400)
ap.add_argument("--kinds", default="hydrolysis,missing_linker,missing_node,stacking_fault")
args = ap.parse_args()

calc = get_calculator("mace-mp", model=args.model, default_dtype=args.dtype)
out = Path(args.out)
for name in args.cofs:
    d = out / name
    if (d / "formation_energies.json").exists():
        print(f"[{name}] already done, skipping", flush=True)
        continue
    d.mkdir(parents=True, exist_ok=True)
    cof = supercell(model_cof(name), (1, 1, 2))
    r = relax_framework(cof, calc, args.fmax, optimizer=args.optimizer, symprec=args.symprec)
    pristine = r.atoms.copy()
    pristine.calc = None
    pristine.info = dict(cof.info)
    print(f"[{name}] pristine relaxed (cell too): {r.steps} steps, converged={r.converged}, "
          f"a = {pristine.cell.lengths()[0]:.2f} A, c = {pristine.cell.lengths()[2]:.2f} A", flush=True)
    fw = Framework(pristine, symprec=0.05)
    kinds = args.kinds.split(",")
    defects = fw.enumerate([k for k in kinds if k != "stacking_fault"])
    if "stacking_fault" in kinds:
        defects += fw.unique(fw.stacking_faults({"AB": fw.stacking_shifts()["AB"],
                                                 "slip_ab": fw.stacking_shifts()["slip_ab"]}))
    results, structures = compute_formation_energies(
        pristine, defects, calc, fmax=args.fmax, steps=args.steps, optimizer=args.optimizer,
        log=lambda m, name=name: print(f"[{name}] {m}", flush=True))
    for label, atoms in structures.items():
        write(d / f"{label.replace('/', '_')}.extxyz", atoms)
    rows = [fe.as_dict() | {"multiplicity": dd.multiplicity} for fe, dd in zip(results, defects)]
    (d / "formation_energies.json").write_text(json.dumps(rows, indent=2))
    (d / "defects.json").write_text(json.dumps([dd.summary() for dd in defects], indent=2))
