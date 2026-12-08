# %% [markdown]
# # Tutorial 2: Formation energies with an ML potential
#
# Which linkage hydrolyses most easily? Experimentally, boronate-ester COFs are known
# to be moisture-sensitive, imines are reversible, and β-ketoenamines are robust because
# the keto-enamine tautomer locks the linkage. Here we compute hydrolysis and
# missing-linker formation energies for the three chemistries with the universal
# MACE-MP-0 potential.
#
# To keep it laptop-sized (about 10 minutes on 4 CPU cores) we use single-layer cells, so
# every layer carries the same defect, and look at missing linkers only. The production protocol (two-layer cells, more
# defect types, then DFT) is in `examples/ml_screen.py` and the [worked example](../worked_example.md).
#
# Needs `pip install "frameflaw[mace]"`.

# %%
import warnings

warnings.filterwarnings("ignore")

from frameflaw import Framework, model_cof
from frameflaw.energetics import compute_formation_energies, get_calculator

calc = get_calculator("mace-mp", model="medium", default_dtype="float32")

# %% [markdown]
# ## Relax the pristine frameworks first, including the cell
#
# The idealised model COFs have linear C–C=N–C arms, a symmetric saddle point.
# `relax_framework` rattles the atoms, relaxes positions and cell, restores the space
# group the structure has found and relaxes again with that symmetry kept. Skipping this
# step gives meaningless (large negative) formation energies, because every defect would
# relax strain that the pristine cell keeps; losing the symmetry would split one defect
# into many "different" ones.

# %%
from frameflaw.energetics import relax_framework

pristine = {}
for name in ["imine", "ketoenamine", "boronate"]:
    cof = model_cof(name)
    r = relax_framework(cof, calc)
    pristine[name] = r.atoms
    print(f"{name:12s} a = {cof.cell.lengths()[0]:.2f} -> {r.atoms.cell.lengths()[0]:.2f} A   "
          f"c = {r.atoms.cell.lengths()[2]:.2f} A   {Framework(r.atoms, symprec=0.05).spacegroup}")

# %% [markdown]
# ## Missing linkers on the relaxed cells
#
# A missing linker is the defect that matters for lability: a whole diamine (or
# tetraol) monomer is hydrolysed off. The per-bond energy is comparable between
# chemistries because each broken bond consumes one water.

# %%
rows = {}
for name, atoms in pristine.items():
    fw = Framework(atoms, symprec=0.05)
    defects = fw.unique(fw.missing_linkers())
    results, _ = compute_formation_energies(atoms, defects, calc, fmax=0.05, steps=300,
                                            optimizer="LBFGS")
    fe = results[0]
    rows[name] = fe
    print(f"{name:12s} {fe.label:20s} x{fe.multiplicity}  E_f = {fe.energy:6.2f} eV  "
          f"per bond {fe.per_bond:6.2f} eV   {fe.reaction}")

# %% [markdown]
# The ordering boronate < imine < β-ketoenamine is the experimental ordering of
# moisture stability: boronate esters lose monomers downhill, imines are close to
# thermoneutral (reversible), and the β-ketoenamine is locked by its tautomer.
#
# The energies use gas-phase water at 0 K. Shift its chemical potential to model humid
# or dry conditions; every broken bond consumes one water, so the ranking stays:

# %%
for dmu in (0.0, -0.3, -0.6):
    # E_f(dmu) = E_f - n_H2O * dmu, and n_H2O equals the number of broken bonds
    shifted = {n: fe.per_bond - dmu for n, fe in rows.items()}
    print(f"dmu(H2O) = {dmu:+.1f} eV, per bond: " + ", ".join(f"{n} {e:+.2f}" for n, e in shifted.items()))

# %% [markdown]
# A lower water chemical potential (dry conditions, entropy of gas-phase water) makes
# every hydrolysis less favourable by the same amount per bond.
#
# Universal ML potentials are a ranking tool. Take the symmetry-unique defects that
# matter to DFT with a bundle (see [Running DFT on a cluster](../cluster.md)), and
# check how much the ranking moves. The full screen of all defect types is on the
# [ML screen](../ml_screen.md) page.
