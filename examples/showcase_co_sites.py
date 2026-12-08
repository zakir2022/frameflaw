"""Showcase: are defect-derived Co sites better CO2-cycloaddition sites than ideal Co-N4?

Pipeline (the worked example of the manual):

1. take ML-relaxed defect cells from ``examples/ml_screen.py`` (or build and relax them here);
2. find metal-binding pockets next to each defect;
3. put Co(II) in each unique pocket and add the epoxide and CO2 intermediates;
4. build the ideal Co-N4 reference (Co-porphyrin) the same way;
5. write one DFT bundle with every model in every spin state plus gas references;
6. optionally (``--ml-preview``) relax every model with MACE-MP for a first ranking.

After the DFT runs: ``frameflaw collect <bundle>`` and ``python examples/plot_showcase.py <bundle>``.

    python examples/showcase_co_sites.py --screen ml_screen --out bundles/showcase_co_sites
"""

from __future__ import annotations

import argparse
import json
import warnings
from pathlib import Path

from ase.io import read

from frameflaw.build import model_cof, supercell
from frameflaw.bundles import site_bundle
from frameflaw.defects import Framework
from frameflaw.pockets import build_site_models, find_defect_pockets, reference_site_models, unique_pockets

warnings.filterwarnings("ignore", category=UserWarning)

DEFECTS = {  # COF -> defects whose pockets are screened
    "ketoenamine": ["missing_linker-n-01", "hydrolysis-01"],
    "boronate": ["missing_node-e-01", "hydrolysis-01"],
    "imine": ["hydrolysis-01"],
}


def relaxed_defects(screen: Path | None):
    """Yield (cof, label, Defect-with-relaxed-atoms)."""
    for cof, labels in DEFECTS.items():
        if screen and (screen / cof / "pristine.extxyz").exists():
            pristine = read(screen / cof / "pristine.extxyz")
            pristine.calc = None
            cell = pristine.cell.array.copy()
            cell[2] /= 2  # the screen uses a (1, 1, 2) supercell
            pristine.info["primitive_cell"] = cell.tolist()
        else:
            pristine = supercell(model_cof(cof), (1, 1, 2))
        fw = Framework(pristine, symprec=0.05)
        built = {d.label: d for d in fw.enumerate(["hydrolysis", "missing_linker", "missing_node"])}
        for label in labels:
            if label not in built:
                continue
            d = built[label]
            f = screen / cof / f"{label}.extxyz" if screen else None
            if f and f.exists():
                a = read(f)
                a.calc = None
                d.atoms = a
            yield cof, label, d


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--screen", type=Path, default=None, help="output folder of ml_screen.py")
    ap.add_argument("--out", type=Path, default=Path("showcase_co_sites"))
    ap.add_argument("--code", default="vasp")
    ap.add_argument("--scheduler", default="slurm")
    ap.add_argument("--max-pockets", type=int, default=2, help="per defect")
    ap.add_argument("--ml-preview", action="store_true")
    args = ap.parse_args()

    models, table = [], []
    for cof, label, d in relaxed_defects(args.screen):
        pockets = sorted(unique_pockets(d.atoms, find_defect_pockets(d)), key=lambda p: -len(p.acidic_h))
        for k, p in enumerate(pockets[: args.max_pockets]):
            prefix = f"{cof}_{label}_"
            ms = build_site_models(d.atoms, [p], ["Co"], "CO2_cycloaddition", prefix=prefix)
            for m in ms:
                m.name = m.name.replace("pocket00", f"pocket{k:02d}")
            models += ms
            table.append({"cof": cof, "defect": label, "pocket": k, **p.to_dict(), "charge": ms[0].charge})
            print(f"{cof:12s} {label:22s} pocket {k}: {p.kind:5s} x{p.multiplicity} charge {ms[0].charge:+d}")

    # ideal Co-N4 reference: Co-porphyrin in a periodic box (replace with your Co-porphyrin COF CIF)
    from reticore.data import example_path

    porphine = read(example_path("porphine"))
    ideal = reference_site_models(porphine, ["Co"], "CO2_cycloaddition", prefix="ideal_CoN4_")
    models += ideal
    print(f"ideal Co-N4 reference: {len(ideal)} models")

    root = site_bundle(models, args.out, code=args.code, scheduler=args.scheduler,
                       name="frameflaw-showcase", gases=["CO2", "epoxide"])
    (root / "pockets.json").write_text(json.dumps(table, indent=2))
    print(f"bundle: {root} ({len(json.loads((root / 'manifest.json').read_text())['jobs'])} jobs)")

    if args.ml_preview:
        ml_preview(models, root)


def ml_preview(models, root: Path) -> None:
    """MACE-MP relaxation of every model (lowest spin not resolved: ML has no spin)."""
    from ase.build import molecule

    from frameflaw.energetics import get_calculator, relax

    calc = get_calculator("mace-mp", default_dtype="float32")
    rows, energies = [], {}
    for m in models:
        mi = m.metal_index
        near = [i for i in range(len(m.atoms)) if m.atoms.get_distance(mi, i, mic=True) > 7.0]
        r = relax(m.atoms, calc, fmax=0.05, steps=300, fix=near, optimizer="LBFGS")
        energies[m.name] = r.energy
        print(f"ML {m.name:48s} E = {r.energy:10.3f} eV")
    from reticore.adsorbates import template

    gas = {}
    for g in ("CO2", "epoxide"):
        mol = molecule("CO2") if g == "CO2" else template("epoxide").copy()
        mol.center(vacuum=6.0)
        mol.pbc = True
        gas[g] = relax(mol, calc, fmax=0.02, steps=300).energy
    for m in models:
        if m.state == "*":
            continue
        base = m.name.rsplit("_", 1)[0]
        ads = m.state.lstrip("*")
        rows.append({"group": base, "adsorbate": ads,
                     "E_ads_ML_eV": round(energies[m.name] - energies[f"{base}_clean"] - gas[ads], 3)})
    (root / "ml_preview.json").write_text(json.dumps(rows, indent=2))
    for r in rows:
        print(r)


if __name__ == "__main__":
    main()
