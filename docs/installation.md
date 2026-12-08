# Installation

FrameFlaw needs **Python 3.11 or newer**. The core (defect generation, symmetry,
formation-energy bookkeeping, PXRD and pores) depends on ASE, NumPy, SciPy, spglib and
the shared core library reticore (DFT inputs, job bundles, metalation, intermediates),
all installed from PyPI.

## pip

```bash
pip install frameflaw             # core, including reticore>=0.4.0
pip install "frameflaw[mace]"     # + MACE-MP machine-learned potential (CPU or GPU)
pip install "frameflaw[plot]"     # + matplotlib for the figures
```

From a clone of the repository (for the data, examples and this manual):

```bash
git clone https://github.com/zakir2022/frameflaw.git
cd frameflaw
pip install -e ".[plot,docs,dev]" # plotting, this manual, tests
```

MACE dispersion corrections need `torch-dftd` (`pip install torch-dftd`).

## conda

```bash
conda create -n frameflaw -c conda-forge python=3.12 ase numpy scipy spglib matplotlib
conda activate frameflaw
pip install "frameflaw[mace]"
```

## Check the install

```bash
frameflaw model imine -o imine.cif --layers 2
frameflaw info imine.cif
pytest -q            # about 60 tests, a few seconds
```

`frameflaw info` should report 12 imine linkages, 4 nodes and 6 linkers in two layers,
space group P6/m.
