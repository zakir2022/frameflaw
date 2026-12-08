# Running DFT on a cluster

FrameFlaw writes **job bundles** through the shared `reticore.jobs` module
(`pip install frameflaw[dft]`). A bundle is a self-contained folder:

```text
bundle/
├── README.txt          what to do, in four steps
├── manifest.json       every job, its role and the reaction stoichiometry
├── defects.json        summary of each defect
├── jobs.txt            one line per job: directory and code
├── run_one.sh          runs one job (module loads and launch command)
├── submit.sh           SLURM/PBS array, or a local loop
├── pristine/           POSCAR INCAR KPOINTS structure.xyz provenance.json
├── defect_missing_linker-n-01/
├── mol_C6H8N2/         released monomer in a box, Gamma point
└── mol_H2O/            reference molecule
```

## Formation-energy bundles

```python
from frameflaw.bundles import defect_bundle
defect_bundle(pristine, defects, "bundle", code="vasp", scheduler="server.toml",
              structures=ml_relaxed)      # optional ML-relaxed starting geometries
```

or `frameflaw bundle cof.cif --code vasp --scheduler server.toml -o bundle`.

Framework and molecule cells are closed shell, so the VASP inputs use `ISPIN = 1`,
PBE with D3(BJ) (`IVDW = 12`), 500 eV cut-off and a Γ-centred k-grid with spacing
about 25 Å⁻¹·Å (Γ only for molecules). Change anything with `incar={...}`.

## Catalytic-site bundles

```python
from frameflaw.bundles import site_bundle
site_bundle(models, "sites", gases=["CO2", "epoxide"], hubbard_u={"Co": 3.32})
```

Every model is written once per plausible spin state (`NUPDOWN`), with Dudarev +U on
the metal (Materials Project values by default, {data}`frameflaw.bundles.HUBBARD_U`).

## Your server

Describe the server once in a TOML file and pass its path as `scheduler`:

```toml
kind = "slurm"
header = ["#SBATCH -p normal", "#SBATCH -N 1", "#SBATCH --ntasks-per-node=64", "#SBATCH -t 48:00:00"]
setup = ["module load vasp/6.4.2"]
max_parallel = 8

[commands]
vasp = "mpirun vasp_std > vasp.out 2>&1"
```

## POTCARs

POTCARs are licensed and are never written by FrameFlaw. Concatenate PAW_PBE
potentials in POSCAR species order in each job directory (recommended: `H`, `B`, `C`,
`N`, `O`, `Co_pv` or `Co`). `README.txt` in each bundle has a one-line loop for this.

## Collecting results

Copy the finished bundle back and run

```bash
frameflaw collect bundle/
```

It parses every job (VASP, QE or CP2K), writes `results.csv`, and then
`formation_energies.csv` (defect bundles) or `adsorption_energies.csv` (site bundles,
lowest spin state per model and `E_ads = E(*X) − E(*) − E(X)`). Unfinished jobs are
reported with their status and an empty energy.
