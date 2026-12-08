# FrameFlaw

**Chemically valid defects and edge sites in covalent organic frameworks, screened as catalytic sites.**

Real COFs are never perfect. Linkages hydrolyse, monomers fail to condense, layers slip.
Experiments suggest that the groups left behind (aldehydes, amines, catechols, enols,
nitriles) can bind metals and act as catalytic sites, but they are rarely modelled
systematically. FrameFlaw builds these defects with correct terminal groups for each
linkage chemistry, reduces them by symmetry, computes their formation energies with
an ML potential and then DFT, and hands every new pocket to the catalysis stack.

```text
pristine COF ─► linkages + building blocks ─► defects (hydrolysis · missing linker/node · edge · stacking fault)
                imine · β-ketoenamine ·          capped, balanced, symmetry-unique
                boronate ester · triazine
             ─► formation energies (ML ─► DFT bundles) ─► new pockets ─► metal + intermediates + spin states
```

```{toctree}
:maxdepth: 2
:caption: Getting started

installation
quickstart
concepts
```

```{toctree}
:maxdepth: 1
:caption: Tutorials

tutorials/01_hydrolysis_and_unique_defects
tutorials/02_ml_formation_energies
tutorials/03_defect_pockets_to_sites
tutorials/04_pxrd_and_pores
worked_example
ml_screen
```

```{toctree}
:maxdepth: 2
:caption: Reference

cluster
cli
api
faq
related
```
