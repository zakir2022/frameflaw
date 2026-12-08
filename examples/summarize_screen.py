"""Summarise an ML screen: markdown table and a per-bond formation-energy chart.

    python examples/summarize_screen.py ml_screen -o ml_screen_summary
"""

import argparse
import json
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("screen", type=Path)
ap.add_argument("-o", "--output", type=Path, default=Path("ml_screen_summary"))
args = ap.parse_args()

rows = []
for f in sorted(args.screen.glob("*/formation_energies.json")):
    for r in json.loads(f.read_text()):
        rows.append({"cof": f.parent.name, **r})

lines = ["| COF | Defect | x | E_f (eV) | per bond (eV) | Reaction |", "|---|---|---|---|---|---|"]
for r in rows:
    pb = "" if r["E_f_per_bond_eV"] is None else f"{r['E_f_per_bond_eV']:.2f}"
    lines.append(f"| {r['cof']} | {r['label']} | {r['multiplicity']} | {r['E_f_eV']:.2f} | {pb} | "
                 f"{r['reaction']} |")
args.output.with_suffix(".md").write_text("\n".join(lines) + "\n")
print("\n".join(lines))

kinds = ["hydrolysis", "missing_linker", "missing_node"]
cofs = sorted({r["cof"] for r in rows}, key=["boronate", "imine", "ketoenamine", "triazine"].index)
fig, ax = plt.subplots(figsize=(6, 3.5))
w = 0.26
for k, kind in enumerate(kinds):
    vals = []
    for c in cofs:
        v = [r["E_f_per_bond_eV"] for r in rows if r["cof"] == c and r["kind"] == kind]
        vals.append(v[0] if v and v[0] is not None else np.nan)
    ax.bar(np.arange(len(cofs)) + (k - 1) * w, vals, w, label=kind.replace("_", " "))
ax.axhline(0, color="k", lw=0.8)
ax.set_xticks(np.arange(len(cofs)), cofs)
ax.set_ylabel("Formation energy per broken bond (eV)")
ax.set_title("MACE-MP-0 + D3, two AA layers, H2O/HCN at 0 K", fontsize=9)
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(args.output.with_suffix(".png"), dpi=200)
print(f"wrote {args.output}.md/.png")
