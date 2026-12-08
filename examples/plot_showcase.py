"""Bar chart of epoxide and CO2 binding at defect-derived Co sites versus ideal Co-N4.

    python examples/plot_showcase.py bundles/showcase_co_sites            # DFT (after frameflaw collect)
    python examples/plot_showcase.py bundles/showcase_co_sites --ml       # MACE-MP preview
"""

import argparse
import csv
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("bundle", type=Path)
ap.add_argument("--ml", action="store_true", help="plot ml_preview.json instead of DFT results")
ap.add_argument("-o", "--output", default="showcase_co_sites.png")
args = ap.parse_args()

if args.ml:
    rows = json.loads((args.bundle / "ml_preview.json").read_text())
    data = {(r["group"], r["adsorbate"]): r["E_ads_ML_eV"] for r in rows}
    title = "MACE-MP preview (no spin; DFT replaces this)"
else:
    with (args.bundle / "adsorption_energies.csv").open() as f:
        rows = [r for r in csv.DictReader(f) if r.get("E_ads_eV")]
    data = {(r["group"], r["state"].lstrip("*")): float(r["E_ads_eV"]) for r in rows}
    title = "PBE+U-D3, lowest spin state"

groups = sorted({g for g, _ in data}, key=lambda g: (not g.startswith("ideal"), g))
x = np.arange(len(groups))
fig, ax = plt.subplots(figsize=(max(5, 0.9 * len(groups) + 2), 3.8))
for k, (ads, color) in enumerate((("epoxide", "#3b6fb6"), ("CO2", "#d0743c"))):
    ax.bar(x + (k - 0.5) * 0.38, [data.get((g, ads), np.nan) for g in groups], 0.38, label=f"*{ads}", color=color)
ax.axhline(0, color="k", lw=0.8)
def nice(g: str) -> str:
    if g.startswith("ideal"):
        return "ideal\nCo-N4"
    cof = g.split("_")[0]
    defect, pocket = g[len(cof) + 1:].split("_pocket")
    kind = defect.split("-")[0].replace("_", "\n")
    return f"{cof}\n{kind}\npocket {int(pocket[:2])}"


ax.set_xticks(x, [nice(g) for g in groups], fontsize=7)
ax.set_ylabel(r"$E_\mathrm{ads}$ (eV)")
ax.set_title(title, fontsize=9)
ax.legend()
fig.tight_layout()
fig.savefig(args.output, dpi=200)
print(f"wrote {args.output}")
