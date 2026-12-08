"""Command-line interface: ``frameflaw <command> ...``.

=============  ===============================================================
``info``       linkages, building blocks, symmetry and layers of a structure
``enumerate``  build symmetry-unique defects and write them (CIF + JSON)
``energies``   ML-potential formation energies (MACE-MP by default)
``pockets``    metal-binding pockets around each defect
``pxrd``       simulated powder pattern and pore metrics
``bundle``     DFT job bundle for formation energies (needs reticore)
``collect``    formation or adsorption energies from a finished bundle
``model``      write one of the idealised model COFs
=============  ===============================================================
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from ase.io import read, write

from .build import model_cof, supercell
from .defects import KINDS, Framework

DEFAULT_KINDS = "hydrolysis,missing_linker,missing_node"


def _load(args) -> Framework:
    atoms = read(args.structure)
    if args.supercell:
        atoms = supercell(atoms, tuple(args.supercell))
    return Framework(atoms, symprec=args.symprec)


def _defects(fw: Framework, args):
    kinds = args.kinds.split(",")
    return fw.enumerate(kinds, edge_axis=args.edge_axis, edge_width=args.edge_width)


def _write_defects(defects, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for d in defects:
        write(out / f"{d.label}.cif", d.atoms)
        for k, m in enumerate(d.released):
            write(out / f"{d.label}.released{k}.xyz", m)
    (out / "defects.json").write_text(json.dumps([d.summary() for d in defects], indent=2))


def cmd_info(args) -> int:
    fw = _load(args)
    print(json.dumps(fw.describe(), indent=2))
    return 0


def cmd_model(args) -> int:
    atoms = model_cof(args.linkage, layers=args.layers)
    write(args.output, atoms)
    print(f"wrote {args.output}: {atoms.get_chemical_formula()}")
    return 0


def cmd_enumerate(args) -> int:
    fw = _load(args)
    defects = _defects(fw, args)
    _write_defects(defects, Path(args.output))
    for d in defects:
        print(f"{d.label:28s} x{d.multiplicity:<3d} {d.atoms.get_chemical_formula():18s} "
              f"released: {', '.join(m.get_chemical_formula() for m in d.released) or '-'}")
    print(f"{len(defects)} unique defects written to {args.output}/")
    return 0


def cmd_energies(args) -> int:
    from .energetics import compute_formation_energies, get_calculator, relax_framework

    if args.committee:
        return _energies_committee(args)
    fw = _load(args)
    calc = get_calculator(args.calculator)
    pristine = relax_framework(fw.atoms, calc, args.fmax).atoms
    pristine.calc = None
    fw = Framework(pristine, symprec=min(args.symprec, 0.05))
    defects = _defects(fw, args)
    results, structures = compute_formation_energies(pristine, defects, calc, args.fmax, args.steps,
                                                     local_radius=args.local_radius, log=print)
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    for label, a in structures.items():
        write(out / f"{label.replace('/', '_')}.extxyz", a)
    (out / "formation_energies.json").write_text(json.dumps([r.as_dict() for r in results], indent=2))
    print(f"results in {out}/formation_energies.json")
    return 0


def _energies_committee(args) -> int:
    from .energetics import committee_formation_energies, get_calculator, relax_framework

    names = list(dict.fromkeys(n.strip() for n in args.committee.split(",") if n.strip()))
    if len(names) < 2:
        raise SystemExit("--committee needs two or more different potentials")
    calcs = {n: get_calculator(n) for n in names}
    fw = _load(args)
    # One shared pristine geometry (relaxed with the first potential) so every defect is the same.
    pristine = relax_framework(fw.atoms, calcs[names[0]], args.fmax).atoms
    pristine.calc = None
    fw = Framework(pristine, symprec=min(args.symprec, 0.05))
    defects = _defects(fw, args)
    summary, per_model = committee_formation_energies(
        pristine, defects, calcs, threshold=args.std_threshold, fmax=args.fmax, steps=args.steps,
        local_radius=args.local_radius, log=print)
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    (out / "formation_energies_committee.json").write_text(json.dumps({
        "potentials": names, "std_threshold_eV": args.std_threshold,
        "defects": [c.as_dict() for c in summary],
        "per_potential": {n: [r.as_dict() for r in res] for n, res in per_model.items()},
    }, indent=2))
    flagged = [c.label for c in summary if c.flagged]
    print(f"{len(flagged)} of {len(summary)} defects flagged for DFT; "
          f"results in {out}/formation_energies_committee.json")
    return 0


def cmd_pockets(args) -> int:
    from .pockets import find_defect_pockets, unique_pockets

    fw = _load(args)
    rows = []
    for d in _defects(fw, args):
        for p in unique_pockets(d.atoms, find_defect_pockets(d)):
            rows.append({"defect": d.label, **p.to_dict()})
            print(f"{d.label:28s} {p.kind:6s} x{p.multiplicity}  donors {list(p.donors)}  "
                  f"acidic H {list(p.acidic_h)}")
    if args.output:
        Path(args.output).write_text(json.dumps(rows, indent=2))
    return 0


def cmd_pxrd(args) -> int:
    from .analysis import pore_metrics, powder_pattern

    atoms = read(args.structure)
    p = powder_pattern(atoms, wavelength=args.wavelength, two_theta=(args.min, args.max), fwhm=args.fwhm)
    for pk in p.strongest(args.peaks):
        print(f"2theta {pk.two_theta:7.3f}  d {pk.d:7.3f} A  hkl {pk.hkl}  I {pk.intensity:6.1f}")
    print(json.dumps(pore_metrics(atoms).as_dict()))
    if args.output:
        import numpy as np

        np.savetxt(args.output, np.c_[p.two_theta, p.intensity], header="two_theta intensity", fmt="%.4f")
    return 0


def cmd_bundle(args) -> int:
    from .bundles import defect_bundle

    fw = _load(args)
    defects = _defects(fw, args)
    out = defect_bundle(fw.atoms, defects, args.output, code=args.code, scheduler=args.scheduler,
                        archive=args.archive)
    print(f"bundle written: {out}")
    return 0


def cmd_collect(args) -> int:
    from .bundles import collect_adsorption_energies, collect_formation_energies

    root = Path(args.bundle)
    manifest = json.loads((root / "manifest.json").read_text())
    roles = {j.get("metadata", {}).get("role") for j in manifest["jobs"]}
    rows = collect_formation_energies(root) if "defect" in roles else collect_adsorption_energies(root)
    for r in rows:
        print(json.dumps(r))
    return 0


def main(argv: list[str] | None = None) -> int:
    from . import __version__

    ap = argparse.ArgumentParser(prog="frameflaw", description=__doc__.splitlines()[0])
    ap.add_argument("--version", action="version", version=f"frameflaw {__version__}")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def structure_args(p):
        p.add_argument("structure", help="CIF/POSCAR/extxyz of the pristine framework")
        p.add_argument("--supercell", type=int, nargs=3, metavar=("NA", "NB", "NC"))
        p.add_argument("--symprec", type=float, default=0.1)

    def defect_args(p):
        p.add_argument("--kinds", default=DEFAULT_KINDS, help=f"comma list from {','.join(KINDS)}")
        p.add_argument("--edge-axis", type=int, default=0)
        p.add_argument("--edge-width", type=float, default=0.5)

    p = sub.add_parser("info", help="describe linkages, blocks and symmetry")
    structure_args(p)
    p.set_defaults(func=cmd_info)

    p = sub.add_parser("model", help="write an idealised model COF")
    p.add_argument("linkage", choices=["imine", "ketoenamine", "boronate", "triazine"])
    p.add_argument("-o", "--output", default="model.cif")
    p.add_argument("--layers", type=int, default=1)
    p.set_defaults(func=cmd_model)

    p = sub.add_parser("enumerate", help="write symmetry-unique defects")
    structure_args(p)
    defect_args(p)
    p.add_argument("-o", "--output", default="frameflaw_out")
    p.set_defaults(func=cmd_enumerate)

    p = sub.add_parser("energies", help="ML formation energies")
    structure_args(p)
    defect_args(p)
    p.add_argument("--calculator", default="mace-mp")
    p.add_argument("--fmax", type=float, default=0.05)
    p.add_argument("--steps", type=int, default=400)
    p.add_argument("--local-radius", type=float, default=None)
    p.add_argument("--committee", metavar="NAMES",
                   help="comma list of two or more potentials (e.g. mace-mp,orb-v3,mattersim); "
                        "reports mean and spread per defect and flags large spreads for DFT")
    p.add_argument("--std-threshold", type=float, default=0.15,
                   help="spread (eV) above which a defect is flagged for DFT (default 0.15)")
    p.add_argument("-o", "--output", default="frameflaw_out")
    p.set_defaults(func=cmd_energies)

    p = sub.add_parser("pockets", help="metal-binding pockets around defects")
    structure_args(p)
    defect_args(p)
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_pockets)

    p = sub.add_parser("pxrd", help="powder pattern and pore metrics")
    p.add_argument("structure")
    p.add_argument("--wavelength", type=float, default=1.5406)
    p.add_argument("--min", type=float, default=2.0)
    p.add_argument("--max", type=float, default=40.0)
    p.add_argument("--fwhm", type=float, default=0.25)
    p.add_argument("--peaks", type=int, default=8)
    p.add_argument("-o", "--output")
    p.set_defaults(func=cmd_pxrd)

    p = sub.add_parser("bundle", help="DFT bundle for formation energies")
    structure_args(p)
    defect_args(p)
    p.add_argument("--code", default="vasp", choices=["vasp", "qe", "cp2k", "atk"])
    p.add_argument("--scheduler", default="slurm", help="slurm, pbs, local or a server TOML file")
    p.add_argument("--archive", action="store_true")
    p.add_argument("-o", "--output", default="frameflaw_bundle")
    p.set_defaults(func=cmd_bundle)

    p = sub.add_parser("collect", help="read a finished bundle")
    p.add_argument("bundle")
    p.set_defaults(func=cmd_collect)

    args = ap.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
