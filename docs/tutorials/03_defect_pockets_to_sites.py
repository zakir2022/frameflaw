# %% [markdown]
# # Tutorial 3: From a defect pocket to Co sites with CO₂-cycloaddition intermediates
#
# When a β-ketoenamine linker is missing, each node arm it was bound to becomes an enol
# (=CH–OH) next to a keto oxygen: an acetylacetonate-like O,O pocket. When a boronate
# ester loses a node, the catechols it was bound to are freed. Both are classic metal
# binders. This tutorial finds such pockets, puts Co(II) in them, adds the epoxide and CO₂
# intermediates of CO₂ cycloaddition with every spin state, and writes DFT inputs.
#
# Uses reticore, which is installed with FrameFlaw. Runs in seconds; the optional ML
# relaxation at the end takes a few minutes.

# %%
import warnings

warnings.filterwarnings("ignore")

from frameflaw import Framework, find_defect_pockets, model_cof, supercell, unique_pockets

fw = Framework(supercell(model_cof("ketoenamine"), (1, 1, 2)))
defect = fw.unique(fw.missing_linkers())[0]
pockets = unique_pockets(defect.atoms, find_defect_pockets(defect))
for p in pockets:
    print(p.kind, "x", p.multiplicity, "donors", [f"{defect.atoms[i].symbol}{i}" for i in p.donors],
          "acidic H", list(p.acidic_h))

# %% [markdown]
# One O,O pocket (two by symmetry, one on each node next to the vacancy). Binding a metal
# displaces the enol proton, so Co(II) gives a cell of charge +1; a counter-ion or an
# axial ligand restores neutrality.
#
# The same search on the boronate COF finds the freed catechols:

# %%
fwb = Framework(supercell(model_cof("boronate"), (1, 1, 2)))
db = fwb.unique(fwb.missing_nodes())[0]
for p in unique_pockets(db.atoms, find_defect_pockets(db)):
    print(p.kind, "x", p.multiplicity, "acidic H", len(p.acidic_h), "-> Co(II) cell charge", 2 - len(p.acidic_h))

# %% [markdown]
# A catecholate binds Co(II) as a dianion, so that cell is neutral.
#
# ## Metal, intermediates and spin states

# %%
from frameflaw import build_site_models

models = build_site_models(defect.atoms, pockets, ["Co"], "CO2_cycloaddition", prefix="TpPa_ML_")
for m in models:
    print(f"{m.name:36s} {m.state:9s} charge {m.charge:+d}  unpaired electrons {m.spin_options}")

# %% [markdown]
# Each model will be computed in every listed spin state, because ML potentials and
# default SCF guesses often land in the wrong one.
#
# ## DFT inputs

# %%
from frameflaw.bundles import site_bundle

root = site_bundle(models, "tutorial3_sites", code="vasp", scheduler="local", gases=["CO2", "epoxide"])
print(sorted(p.name for p in root.iterdir())[:8])
print((root / "TpPa_ML_pocket00_O2_Co_clean_S3" / "INCAR").read_text())

# %% [markdown]
# `NUPDOWN` fixes the spin state, Dudarev +U is on Co, and `NELECT` is set for the +1 cell
# from the valence electrons of the standard PAW_PBE POTCARs (`frameflaw.bundles.ZVAL`;
# pass `zval=` if you use different ones).
#
# ## Better geometries first (optional)
#
# Pockets on idealised geometries are only a start. In production, relax the defect with
# an ML potential, search for pockets again (donors move closer, new pockets can appear),
# and then build the models:
#
# ```python
# from frameflaw.energetics import get_calculator, relax
# calc = get_calculator("mace-mp")
# relaxed = relax(defect.atoms, calc, fmax=0.05, steps=300, optimizer="LBFGS").atoms
# defect.atoms = relaxed
# pockets = unique_pockets(relaxed, find_defect_pockets(defect))
# ```
