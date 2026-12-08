# %% [markdown]
# # Tutorial 4: How defects show up in PXRD and pore size
#
# Defective COF samples are usually recognised by weaker, broader low-angle reflections
# and by pore widths that differ from the ideal structure. FrameFlaw simulates both, so
# defect models can be compared with measured patterns and BET pore-size distributions.

# %%
import matplotlib.pyplot as plt

from frameflaw import Framework, model_cof, pattern_similarity, pore_metrics, powder_pattern, supercell

cof = supercell(model_cof("imine"), (2, 2, 1))   # 2x2 in plane: one missing linker per 12
fw = Framework(cof)
missing = fw.unique(fw.missing_linkers())[0]
edge = fw.unique(fw.edges(axis=0, width=0.5))[0]

# %%
patterns = {"pristine": powder_pattern(cof, normalize=False),
            "missing linker (1/12)": powder_pattern(missing.atoms, normalize=False),
            "ribbons (edge)": powder_pattern(edge.atoms, normalize=False)}
ref = patterns["pristine"]
for name, p in patterns.items():
    top = p.strongest(1)[0]
    print(f"{name:22s} strongest {top.hkl_primitive} at {top.two_theta:.2f} deg, "
          f"relative height {p.intensity.max() / ref.intensity.max():.2f}, "
          f"similarity {pattern_similarity(ref, p):.3f}")

# %%
fig, ax = plt.subplots(figsize=(6, 3.5))
for name, p in patterns.items():
    ax.plot(p.two_theta, p.intensity / ref.intensity.max() * 100, label=name)
ax.set_xlim(2, 20)
ax.set_xlabel(r"2$\theta$ (deg, Cu K$\alpha$)")
ax.set_ylabel("Intensity (% of pristine 100)")
ax.legend()
fig.tight_layout()

# %% [markdown]
# Peaks are indexed in the primitive cell (`hkl_primitive`); fractional indices are
# superstructure reflections of the 2x2 cell. Removing one linker in twelve lowers the
# (100) reflection by about 5% and keeps the pattern shape; cutting the layers into
# ribbons destroys it and creates a new low-angle superstructure peak. Ordered defect
# models exaggerate superstructure peaks; random defect distributions
# (`frameflaw.random_defects`) in larger cells average them out.
#
# ## Pores

# %%
for name, atoms in [("pristine", cof), ("missing linker", missing.atoms), ("ribbons", edge.atoms)]:
    m = pore_metrics(atoms)
    print(f"{name:15s} LCD {m.largest_cavity_diameter:5.1f} A   void {m.void_fraction:.2f}   "
          f"N2-accessible {m.accessible_fraction:.2f}")

# %% [markdown]
# This cell has one layer, so the defect repeats in every layer and forms a channel. A
# missing linker merges two hexagonal pores into an elongated one: its width, and so the
# largest cavity diameter, hardly changes, but the void and N2-accessible fractions
# grow. Ribbons open slit pores much wider than the hexagons. Compare these numbers with
# the measured BET pore-size distribution of a defective sample.
