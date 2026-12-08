# Command line

```{eval-rst}
.. automodule:: frameflaw.cli
```

```bash
frameflaw model imine --layers 2 -o imine.cif
frameflaw info imine.cif
frameflaw enumerate imine.cif --kinds hydrolysis,missing_linker,missing_node -o defects/
frameflaw enumerate cof.cif --supercell 2 1 1 --kinds edge --edge-axis 0 --edge-width 0.5
frameflaw energies imine.cif --calculator mace-mp --local-radius 8 -o ml/
frameflaw energies imine.cif --committee mace-mp,orb-v3,mattersim --std-threshold 0.15 -o ml/
frameflaw pockets ml/missing_linker-n-01.extxyz --kinds missing_linker
frameflaw pxrd imine.cif -o imine_pxrd.dat
frameflaw bundle imine.cif --code vasp --scheduler my_server.toml --archive -o bundle/
frameflaw collect bundle/
```

Every command accepts `--supercell NA NB NC` and `--symprec`.

## Which defects need DFT?

`energies --committee` runs the same defects with two or more ML potentials and writes
`formation_energies_committee.json` with the mean, the spread and each potential's value per
defect. The pristine cell is relaxed once, with the first potential, so every potential sees
the same defects. A spread above `--std-threshold` (eV, default 0.15) sets `flag_for_dft`:
the potentials disagree there, so send those defects to the `bundle` step first. Agreement
does not prove a value right (the potentials share much of their training data), but
disagreement is a cheap and reliable warning.

`--calculator` and `--committee` take `mace-mp`, `mace-off` and `emt` directly. With
reticore >= 0.4 installed they also take every name in its ML registry (`orb-v3`,
`mattersim`, `sevennet`, `uma`) and `mace:<model file>` for a fine-tuned MACE model.
