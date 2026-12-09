# Changelog

All notable changes to FrameFlaw are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Zenodo DOI (10.5281/zenodo.24993920): badge and citation in the README, `doi` in CITATION.cff.

## [0.1.0] - 2026-12-08

First public release.

### Added
- Code of conduct, support section and issue templates for the public repository.
- `committee_formation_energies` and `frameflaw energies --committee`: formation energies from
  several ML potentials with their spread; defects above `--std-threshold` are flagged for DFT.

### Changed
- Depends on reticore 0.4.0 from PyPI as a core dependency; the `dft` extra is no longer needed.
- QuantumATK scripts in `data/dft_jobs_atk` refreshed for reticore 0.4.0.
- `get_calculator` passes unknown names to the shared `reticore.ml` registry when installed
  (Orb v3, MatterSim, SevenNet, UMA, fine-tuned `mace:<path>` models).
- Use `reticore.symmetry` (reticore >= 0.2.2) when available; the bundled module stays as fallback.

## [0.1.0.dev0] – 2026-12-03

### Added
- Linkage library: imine (incl. hydrazone/azine), beta-ketoenamine, boronate ester and
  triazine detection with chemistry-specific terminal groups.
- Idealised hcb model COFs for each linkage family.
- Defect generators: hydrolysis, missing linker, missing node, edge, stacking fault,
  random multi-defect cells; spglib-based symmetry reduction with multiplicities.
- Automatic reaction balancing and formation energies with any ASE calculator (MACE-MP).
- Defect-pocket finder, metalation with deprotonation rules and reaction-intermediate
  models through reticore.
- Simulated PXRD and pore metrics.
- DFT job bundles (VASP, QE, CP2K; SLURM/PBS/local) and result collection.
- Command-line interface, Sphinx manual with four tutorials, CI.
