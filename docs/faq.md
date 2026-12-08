# FAQ and common failures

**`ValueError: No supported linkage found`**
: The bond graph did not match any linkage rule. Check the CIF first
  (`reticore.io.validate`): missing hydrogens and disordered atoms are the usual
  cause. Imines need the imine H on carbon; β-ketoenamines need the N–H and a keto O
  on the adjacent ring carbon. For a new linkage, add a `Linkage` with a detector to
  `frameflaw.linkages.LINKAGES`.

**Every defect has multiplicity 1**
: spglib found no symmetry, usually because the structure was relaxed without
  symmetry. Use the symmetric parent cell, or raise `symprec` (`Framework(atoms,
  symprec=0.2)`).

**Hydrolysis defects look strained**
: Both ends of a broken bond stay in the framework, so they are pushed apart and the
  strain is spread over eight bonds. Always relax (ML first) before using the energy.

**Huge negative formation energies**
: The pristine cell was not relaxed in the same way (or not at all). Relax the pristine
  framework *including its cell* first, rattle idealised structures slightly to leave
  symmetric saddle points, and build the defects from that relaxed cell.

**No pockets found**
: Relax the defect first. Idealised geometries keep donor groups too far apart.
  `find_defect_pockets(defect, bite=(2.2, 4.0))` widens the search.

**The edge generator warns that ribbons will interact**
: The removed stripe is narrower than 10 Å. Use a supercell along `edge_axis`.

**MACE asks for `torch-dftd`**
: `pip install torch-dftd`, or `get_calculator("mace-mp", dispersion=False)`.

**Charged cells after metalation**
: A metal in a neutral pocket (amine/aldehyde) leaves the cell charged
  (`SiteModel.charge`). Add counter-ions or an axial ligand, or set `NELECT`
  (`zval=` in `reticore.calc.write_vasp`).

**Where is the PDF manual?**
: Each release builds it on Read the Docs (`formats: [pdf]`) and attaches it to the
  Zenodo record. Locally: `make -C docs latexpdf` (needs LaTeX).
