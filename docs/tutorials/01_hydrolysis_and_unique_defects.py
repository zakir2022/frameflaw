# %% [markdown]
# # Tutorial 1: Hydrolyse imine bonds and list the unique defects
#
# Imine COFs form reversibly, so their linkages can hydrolyse back to an aldehyde and an
# amine. This tutorial builds a two-layer imine COF (1,3,5-triformylbenzene +
# p-phenylenediamine, the COF-LZU1 topology), breaks its imine bonds, and lists the
# symmetry-unique defects with their stoichiometry. It runs in a few seconds on a laptop.

# %%
from frameflaw import Framework, balance, model_cof, supercell

cof = supercell(model_cof("imine"), (1, 1, 2))
fw = Framework(cof)
fw.describe()

# %% [markdown]
# FrameFlaw found 12 imine bonds in the two layers, cut the framework into 4 aldehyde-
# derived nodes (C9H6) and 6 amine-derived linkers (C6H4N2), and found 12 symmetry
# operations (space group P6/m). To use your own structure, replace the first line with
# `cof = ase.io.read("my_cof.cif")`.
#
# ## Every hydrolysed bond, reduced by symmetry

# %%
specs = fw.hydrolysis()
print(len(specs), "candidate bonds")
for spec, mult in fw.reduce(specs):
    print(spec.kind, "bond", spec.cut, "multiplicity", mult)

# %% [markdown]
# All 12 bonds are equivalent, so one calculation covers them. Build it:

# %%
d = fw.unique(specs)[0]
print(d.label, d.atoms.get_chemical_formula(), "added atoms:", [d.atoms[i].symbol for i in d.added])
print(balance(fw.atoms, d))

# %% [markdown]
# The aldehyde carbon got an O and the amine nitrogen two H, exactly one water. Both
# ends stay in the framework, so they were pushed about 2 Å apart (the strain fades over
# eight bonds) to make room for the new groups:

# %%
(e, n), = d.specs[0].cut
print(f"C...N distance: {fw.atoms.get_distance(e, n, mic=True):.2f} A -> "
      f"{d.atoms.get_distance(d.index_map[e], d.index_map[n], mic=True):.2f} A")

# %% [markdown]
# ## All defect types at once

# %%
defects = fw.enumerate(["hydrolysis", "missing_linker", "missing_node", "stacking_fault"])
for d in defects:
    print(f"{d.label:26s} x{d.multiplicity:<2d} {d.atoms.get_chemical_formula():14s} "
          f"{str(balance(fw.atoms, d))}")

# %% [markdown]
# A missing linker leaves two aldehydes behind and releases p-phenylenediamine; a missing
# node leaves three amines and releases 1,3,5-triformylbenzene. Stacking faults change
# no atoms. Note that with two layers in the cell the "stacking fault" is really a
# different stacking of the whole crystal; use more layers for an isolated fault.
#
# ## Other linkage chemistries
#
# The same code handles β-ketoenamine, boronate ester and triazine COFs, each with its
# own terminal groups:

# %%
for name in ["ketoenamine", "boronate", "triazine"]:
    f = Framework(supercell(model_cof(name), (1, 1, 2)))
    for d in f.enumerate(["hydrolysis", "missing_linker", "missing_node"]):
        print(f"{name:12s} {d.label:22s} x{d.multiplicity:<2d} {balance(f.atoms, d)}")

# %% [markdown]
# ## Write the structures
#
# Every defect is an ASE `Atoms` object, so any ASE writer works. The released monomers
# are free molecules in a box, ready for the reference calculations.

# %%
from pathlib import Path

from ase.io import write

out = Path("tutorial1_defects")
out.mkdir(exist_ok=True)
for d in defects:
    write(out / f"{d.label}.cif", d.atoms)
sorted(p.name for p in out.iterdir())
