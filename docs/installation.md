# Installation

FrameFlaw needs **Python 3.11 or newer**. The core (defect generation, symmetry,
formation-energy bookkeeping, PXRD and pores) depends only on ASE, NumPy, SciPy and
spglib.

## pip

```bash
git clone https://github.com/zakir2022/frameflaw.git
cd frameflaw
pip install -e .                  # core
pip install -e ".[mace]"          # + MACE-MP machine-learned potential (CPU or GPU)
pip install -e ".[dft]"           # + reticore: DFT inputs, job bundles, metalation, intermediates
pip install -e ".[plot,docs,dev]" # plotting, this manual, tests
```

MACE dispersion corrections need `torch-dftd` (`pip install torch-dftd`).

## conda

```bash
conda create -n frameflaw -c conda-forge python=3.12 ase numpy scipy spglib matplotlib
conda activate frameflaw
pip install -e ".[mace,dft]"
```

## Check the install

```bash
frameflaw model imine -o imine.cif --layers 2
frameflaw info imine.cif
pytest -q            # about 60 tests, a few seconds
```

`frameflaw info` should report 12 imine linkages, 4 nodes and 6 linkers in two layers,
space group P6/m.
