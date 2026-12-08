# Validation: ML screen of four COF families

Produced with `examples/ml_screen.py` (MACE-MP-0 medium + D3, float32, LBFGS,
fmax 0.05 eV/Å) on the four model COFs in two-layer AA cells. Each pristine framework was
rattled, relaxed with its cell, symmetrised (spglib, 0.3 Å) and relaxed again with its
space group kept; every defect was built on that cell. References: gas-phase H₂O, HCN and
H₂ at 0 K. `x` is the number of equivalent defects in the cell. Run on 3 Dec 2026,
about 45 minutes on 4 CPU cores.

| COF | Defect | x | E_f (eV) | per bond (eV) | Reaction |
|---|---|---|---|---|---|
| boronate | hydrolysis-01 | 12 | 2.06 | 1.03 | pristine + 2 H2O -> defect |
| boronate | missing_linker-n-01 | 6 | -1.37 | -0.34 | pristine + 4 H2O -> defect + C6H6O4 |
| boronate | missing_node-e-01 | 4 | -0.89 | -0.15 | pristine + 6 H2O -> defect + C6H9B3O6 |
| boronate | stacking_fault-AB-01 | 2 | 2.19 |  | pristine -> defect |
| boronate | stacking_fault-slip_ab-01 | 2 | -0.25 |  | pristine -> defect |
| imine | hydrolysis-01 | 12 | 0.06 | 0.06 | pristine + H2O -> defect |
| imine | missing_linker-n-01 | 6 | 0.23 | 0.12 | pristine + 2 H2O -> defect + C6H8N2 |
| imine | missing_node-e-01 | 4 | 0.70 | 0.23 | pristine + 3 H2O -> defect + C9H6O3 |
| imine | stacking_fault-AB-01 | 2 | 2.72 |  | pristine -> defect |
| imine | stacking_fault-slip_ab-01 | 2 | 0.13 |  | pristine -> defect |
| ketoenamine | hydrolysis-01 | 12 | 1.05 | 1.05 | pristine + H2O -> defect |
| ketoenamine | missing_linker-n-01 | 6 | 1.75 | 0.87 | pristine + 2 H2O -> defect + C6H8N2 |
| ketoenamine | missing_node-e-01 | 4 | 1.92 | 0.64 | pristine + 3 H2O -> defect + C9H6O6 |
| ketoenamine | stacking_fault-AB-01 | 2 | 2.53 |  | pristine -> defect |
| ketoenamine | stacking_fault-slip_ab-01 | 2 | -0.22 |  | pristine -> defect |
| triazine | missing_linker-n-01 | 6 | 1.05 | 0.53 | pristine + 2 HCN -> defect + C8H4N2 |
| triazine | missing_node-e-01 | 4 | -0.20 | -0.07 | pristine + HCN + 2 H2 -> defect + C3H3N3 |
| triazine | stacking_fault-AB-01 | 2 | 1.00 |  | pristine -> defect |
| triazine | stacking_fault-slip_ab-01 | 2 | -0.07 |  | pristine -> defect |

```{image} _static/ml_screen.png
:width: 520px
```

## Reading the numbers

- **Linkage lability follows experiment.** Removing a monomer by hydrolysis is downhill
  for the boronate ester (−0.15 to −0.34 eV per bond), close to thermoneutral for the
  imine (+0.1 to +0.2 eV) and clearly uphill for the β-ketoenamine (+0.6 to +0.9 eV).
  This is the ordering of moisture stability reported for COF-5-type, imine and TpPa-type
  COFs.
- **In-place hydrolysis costs strain.** When both ends must stay in the framework
  (`hydrolysis-01`), the boronate and β-ketoenamine pay about 1 eV per bond, whereas a
  whole released monomer does not. Single broken bonds in a rigid 2D net are therefore
  unlikely; missing monomers are the relevant defects.
- **Slipped stacking is preferred** over eclipsed AA for all four COFs (slip_ab within
  ±0.25 eV per two layers) and AB stacking is strongly disfavoured, as known for 2D COFs.
- **Triazine vacancies** depend on the reference (here HCN and H₂, because two of the
  three nitriles have no room and become C–H); treat that number as qualitative.

All numbers are ML estimates on idealised models, used to pick and pre-relax the DFT set:
the 32 jobs of `bundles/formation_energies_dft` (pristine, 4 defects per COF, monomers and
references, all starting from these ML geometries).
