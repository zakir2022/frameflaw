# Data: every calculation behind FrameFlaw 0.1

This folder holds the inputs of every calculation used in the manual and the paper,
so each number can be reproduced. DFT outputs will be added next to their inputs
after the runs.

```text
data/
├── ml_screen/                     MACE-MP-0 screen (inputs and outputs, complete)
│   ├── <cof>/pristine.extxyz      relaxed pristine cell (2 AA layers)
│   ├── <cof>/<defect>.extxyz      relaxed defect cells
│   ├── <cof>/molecule_*.extxyz    relaxed released monomers and references
│   ├── <cof>/formation_energies.json, defects.json
│   └── ml_screen_summary.md/.png  table and figure of the docs "ML screen" page
└── dft_jobs/                      DFT inputs (outputs to be added)
    ├── formation_energies_dft/<cof>/   32 jobs: pristine, defects, monomers, H2O/HCN/H2
    └── showcase_co_sites/              26 jobs: Co in defect pockets and Co-N4, every spin state
dft_jobs_atk/                      the same 58 jobs as QuantumATK scripts (atk.py)
```

## Reproducing

| Step | Command |
|---|---|
| ML screen | `python examples/ml_screen.py imine ketoenamine boronate triazine --out data/ml_screen --dtype float32` |
| Formation-energy jobs | `python examples/make_dft_bundles.py data/ml_screen --out data/dft_jobs/formation_energies_dft --stacking slip_ab` |
| Co-site jobs (+ ML preview) | `python examples/showcase_co_sites.py --screen data/ml_screen --out data/dft_jobs/showcase_co_sites --ml-preview` |
| QuantumATK versions | add `--code atk` and `--out data/dft_jobs_atk/...` to the two commands above (no `--ml-preview`) |
| After the DFT runs | `frameflaw collect data/dft_jobs/...` then `python examples/plot_showcase.py data/dft_jobs/showcase_co_sites` |

Software for the committed files: FrameFlaw 0.1.0.dev0, reticore 0.1.1/0.2.x,
ASE 3.30, MACE-MP-0 medium (2023-12-03) with D3(BJ) through torch-dftd; the QuantumATK
scripts were refreshed with reticore 0.4.0. Every job directory also has a `provenance.json`.

## Each DFT job directory

`POSCAR`, `INCAR`, `KPOINTS` (VASP), `structure.xyz` and `provenance.json`;
`manifest.json` at the bundle root lists every job with its role and reaction
stoichiometry. Settings: PBE-D3(BJ), 500 eV, `ISPIN = 1` for closed-shell framework
and molecule cells; spin-polarised with fixed `NUPDOWN` and Dudarev U(Co) = 3.32 eV
for metal sites. Charged cells set `NELECT` from these POTCAR valences:
H 1, B 3, C 4, N 5, O 6, Co 9.

**Not included: POTCARs.** They are licensed by the VASP Software GmbH and cannot be
redistributed. Use PAW_PBE `H`, `B`, `C`, `N`, `O` and `Co`, concatenated in POSCAR
species order. Outputs will be committed without `WAVECAR`/`CHGCAR` (see `.gitignore`);
`OUTCAR`/`vasprun.xml` are kept, compressed if large.

## QuantumATK jobs (`dft_jobs_atk/`)

Same structures and job names as `dft_jobs/`, written for QuantumATK by reticore
0.3.1: LCAO PBE with the PseudoDojo Medium basis, D3(BJ), Dudarev U(Co) = 3.32 eV
on Co d, spin-restricted for closed-shell framework and molecule cells. Each Co
spin state starts from its own initial moment (QuantumATK has no `NUPDOWN`), and
`atk_result.json` reports the moment reached, so check it before comparing spin
states. Charged cells use QuantumATK's `charge` setting, so no valence table is
needed. Run order for limited compute: `showcase_co_sites` (26 jobs) first, then
`formation_energies_dft` (32). Set the `#SBATCH` and `module load` lines in
`submit.sh`, then `sbatch submit.sh`; `frameflaw collect <bundle>` reads the results.
