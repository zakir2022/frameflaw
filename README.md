<h1 align="center">FrameFlaw</h1>

<p align="center">
  <b>Chemically valid defects and edge sites in covalent organic frameworks, screened as catalytic sites.</b>
</p>

<p align="center">
  <a href="https://github.com/zakir2022/frameflaw/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/zakir2022/frameflaw/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Python" src="https://img.shields.io/badge/python-3.11%20%7C%203.12%20%7C%203.13-3776AB?logo=python&logoColor=white">
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-green"></a>
  <a href="https://doi.org/10.5281/zenodo.24993920"><img alt="DOI" src="https://zenodo.org/badge/DOI/10.5281/zenodo.24993920.svg"></a>
  <a href="https://pypi.org/project/frameflaw/"><img alt="PyPI" src="https://img.shields.io/pypi/v/frameflaw"></a>
  <img alt="Status" src="https://img.shields.io/badge/status-alpha-orange">
  <img alt="Built on ASE" src="https://img.shields.io/badge/built%20on-ASE-1f6feb">
</p>

---

## Overview

COF builders and fragmenters (pyCOFBuilder, deCOFpose, ...) produce perfect frameworks,
and MOF defect tools handle missing carboxylate linkers and nodes. Real COFs, however,
contain hydrolysed linkages, unreacted aldehydes and amines, missing monomers and
stacking faults, and experiments suggest these can host catalytic sites. Nobody models
them systematically.

**FrameFlaw does.** It recognises the linkage chemistry of any COF, breaks linkages with
the correct terminal groups for each chemistry, removes building blocks, cuts edges and
slips layers, reduces every candidate by symmetry, balances each defect as a chemical
reaction, computes formation energies with an ML potential and writes DFT job bundles
for the ones that matter. The new pockets (catechols, enol/keto pairs, amine/aldehyde
pairs, exposed N) are handed to the site and catalysis tools of the shared `reticore`
library, so defects become a screenable catalyst space instead of noise.

```
pristine COF ─► linkages + building blocks ─► defects ─► formation energies ─► new pockets
 (any CIF)      imine · β-ketoenamine ·          hydrolysis      ML (MACE) ─► DFT    metal + intermediates
                boronate ester · triazine        missing linker   bundles             + spin states ─► DFT
                                                 missing node · edge · stacking fault
```

> [!NOTE]
> FrameFlaw 0.1.0 is an early (alpha) release; interfaces may still change. Structure handling,
> job bundles and site models come from the shared core library **reticore**.

## Features

| Stage | What FrameFlaw does |
|---|---|
| **Linkage library** | Detects imine (and hydrazone/azine), β-ketoenamine, boronate ester and triazine linkages from connectivity, in any CIF. Each knows its hydrolysis products: –CHO/–NH₂, enol/–NH₂, –B(OH)₂/catechol, and C–H/–C≡N for irreversible triazines. |
| **Defect generators** | Hydrolysed linkages (ends pushed apart and capped), missing linkers, missing nodes, edges (ribbons) and stacking faults (AB, slipped). Random multi-defect cells for concentration series. |
| **Symmetry** | spglib operations, supercell translations included, turned into atom permutations: one representative per orbit, with its multiplicity. |
| **Stoichiometry** | Every defect releases its monomers as capped free molecules and is balanced automatically (H₂O for hydrolysable linkages, HCN for triazines), with optional chemical-potential shifts. |
| **Formation energies** | Any ASE calculator: MACE-MP for screening, DFT for the final numbers. Per-bond hydrolysis energies and Boltzmann populations for comparing linkage chemistries. |
| **Pockets** | Finds bidentate and tridentate N/O pockets next to each defect, with the O–H protons a metal displaces and the formal cell charge. |
| **Catalysis hand-off** | Metalation, intermediates (HER, CO₂RR, NO₃RR, CO₂ cycloaddition) and spin states through `reticore`, identical to ideal-site models. |
| **Observables** | Simulated PXRD (structure factors, Lorentz-polarisation, broadening) and pore metrics (largest cavity diameter, void and N₂-accessible fractions). |
| **DFT bundles** | VASP, Quantum ESPRESSO and CP2K inputs with SLURM/PBS scripts, then `frameflaw collect` for formation and adsorption energies. |

## Installation

```bash
pip install frameflaw             # also installs reticore: DFT bundles, metalation, intermediates
pip install "frameflaw[mace]"     # + MACE-MP ML potential
pip install "frameflaw[plot]"     # + matplotlib for the figures
```

## Quick start

```python
from frameflaw import Framework, balance, model_cof, supercell

cof = supercell(model_cof("imine"), (1, 1, 2))   # or ase.io.read("my_cof.cif")
fw = Framework(cof)
for d in fw.enumerate(["hydrolysis", "missing_linker", "missing_node"]):
    print(d.label, d.multiplicity, balance(fw.atoms, d))
```

```text
hydrolysis-01 12 pristine + H2O -> defect
missing_linker-n-01 6 pristine + 2 H2O -> defect + C6H8N2
missing_node-e-01 4 pristine + 3 H2O -> defect + C9H6O3
```

Command line:

```bash
frameflaw info my_cof.cif
frameflaw enumerate my_cof.cif --supercell 1 1 2 -o defects/
frameflaw energies my_cof.cif --supercell 1 1 2 -o ml/          # MACE-MP
frameflaw bundle my_cof.cif --supercell 1 1 2 --code vasp -o bundle/
frameflaw collect bundle/
```

## Documentation

The user manual (installation, a 10-minute quickstart, four Jupyter tutorials, a worked
example, cluster guide, API reference and FAQ) is in [`docs/`](docs/index.md) and builds
with Sphinx: `pip install -e ".[docs]" && make -C docs html`.

| Tutorial | |
|---|---|
| 1 | Hydrolyse imine bonds and list the unique defects |
| 2 | Formation energies with an ML potential: which linkage is most labile? |
| 3 | From a defect pocket to Co sites with CO₂-cycloaddition intermediates |
| 4 | How defects show up in PXRD and pore size |

## Data

[`data/`](data/README.md) holds the inputs of every calculation in the manual: the full
ML screen (relaxed structures and energies) and the 58 DFT jobs (formation energies and
Co sites), with DFT outputs to follow. POTCARs are not redistributed.

## Scientific caveats

- Generated geometries are starting points. Relax the pristine framework *including its
  cell* first, build defects from that cell, and relax every defect.
- Universal ML potentials are a ranking filter. Confirm formation energies of the key
  defects, and all metal-site energies, with DFT.
- Formation energies refer to the chosen references (gas-phase H₂O and HCN at 0 K by
  default); shift them with `dmu` for synthesis conditions.
- No POTCARs or pseudopotentials are distributed.

## Citation

If you use FrameFlaw in your work, please cite:

Zakir Ullah. *FrameFlaw: chemically valid defects and edge sites in covalent organic
frameworks* (v0.1.0). Zenodo, 2026. https://doi.org/10.5281/zenodo.24993920

```bibtex
@software{ullah_frameflaw_2026,
  author    = {Ullah, Zakir},
  title     = {FrameFlaw: chemically valid defects and edge sites in covalent organic frameworks},
  version   = {0.1.0},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24993920},
  url       = {https://doi.org/10.5281/zenodo.24993920}
}
```

The same details are in [CITATION.cff](CITATION.cff) (GitHub's "Cite this repository" button).
A software paper is in preparation.

## Contributing and support

Bug reports, questions and pull requests are welcome. See
[CONTRIBUTING.md](CONTRIBUTING.md) for how to report a problem, set up a
development install and run the tests, and the [code of conduct](CODE_OF_CONDUCT.md).

## License

MIT, see [LICENSE](LICENSE).

## Contact

**Dr. Zakir Ullah** · Department of Materials Science & Engineering, Chungnam National University, Daejeon, Korea
· [azazay1@gmail.com](mailto:azazay1@gmail.com) · [ORCID 0000-0001-8647-1986](https://orcid.org/0000-0001-8647-1986)
