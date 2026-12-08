# Worked example: defect-derived Co sites versus ideal Co–N4

This example reproduces the central comparison of the FrameFlaw paper end to end: do
Co sites in defect pockets bind the reactants of CO₂ cycloaddition (epoxide and CO₂)
more strongly than the ideal Co–N4 site of a Co-porphyrin COF?

It runs in three stages. Stages 1 and 2 run on a laptop or desktop; stage 3 is the DFT.

## 1. ML screen of defects in four COF families

```bash
python examples/ml_screen.py imine ketoenamine boronate triazine --out ml_screen --dtype float32
```

For each model COF (two AA layers) the script

1. rattles and relaxes the pristine framework, cell included, with MACE-MP-0 + D3;
2. builds every symmetry-unique hydrolysis, missing-linker, missing-node and stacking-fault
   defect on that relaxed cell;
3. relaxes the defects, the released monomers and H₂O/HCN;
4. writes `formation_energies.json` and every relaxed structure (`*.extxyz`).

The results for this release are on the [ML screen](ml_screen.md) page
(raw numbers in `examples/results/ml_screen/`) and are the starting point for the DFT formation-energy bundle (section 3).

## 2. Pockets, Co models and the Co–N4 reference

```bash
python examples/showcase_co_sites.py --screen ml_screen --out bundles/showcase_co_sites
```

For the β-ketoenamine (missing linker, hydrolysis), boronate (missing node, hydrolysis)
and imine (hydrolysis) defects, the script finds the pockets on the ML-relaxed cells,
puts Co(II) in each, adds `*epoxide` and `*CO2`, and builds the ideal Co–N4 site from
Co-porphyrin in the same way (`frameflaw.pockets.reference_site_models`). Every model
is written in every plausible spin state (Co(II): 3 or 1 unpaired electrons, with
parity corrected for each state) with PBE+U(3.32 eV)-D3 inputs. Charged cells get
`NELECT` from the standard PAW_PBE valence counts.

To compare against your own Co-porphyrin COF instead of the molecular Co-porphyrin,
replace the `porphine` structure in the script with your CIF.

Add `--ml-preview` for a first MACE-MP ranking (minutes). ML potentials do not resolve
spin states and are least reliable at open-shell metals, so this preview only checks
that the models are sensible.

### ML preview for this release

On the ML-relaxed defect cells the search finds three Co pockets: the enol/keto O,O
pocket next to a missing β-ketoenamine linker (cell charge +1), the catecholate left by
a missing boronate node (neutral) and a catechol/B–OH pair at a hydrolysed boronate ester
(neutral). Together with the Co-porphyrin reference that is 26 DFT jobs
(`bundles/showcase_co_sites`). The MACE-MP preview:

```{image} _static/showcase_ml_preview.png
:width: 480px
```

| Site | E_ads(epoxide), eV | E_ads(CO₂), eV |
|---|---|---|
| ideal Co–N4 (Co-porphyrin) | −0.42 | −0.06 |
| β-ketoenamine, missing linker, O,O | −1.24 | −0.19 |
| boronate, missing node, catecholate | −2.03 | −0.49 |
| boronate, hydrolysis, O,O | −1.88 | −0.18 |

The defect-derived O-donor Co sites are much more Lewis-acidic towards the epoxide than
Co–N4 in this preview. The magnitudes (up to −2 eV) are suspicious, since the ML potential
has no spin and may favour epoxide ring distortion, so the DFT bundle decides; the
ordering is what the paper will test.

## 3. DFT and the figure

```bash
# on the cluster
cd bundles/showcase_co_sites && sbatch submit.sh
cd bundles/formation_energies_dft && sbatch submit.sh
# back home
frameflaw collect bundles/showcase_co_sites
frameflaw collect bundles/formation_energies_dft
python examples/plot_showcase.py bundles/showcase_co_sites -o fig_co_sites.png
```

`frameflaw collect` keeps the lowest-energy spin state of each model and computes
$E_\text{ads} = E(*X) - E(*) - E(X)$ for X = epoxide, CO₂. The figure plots both
adsorption energies for every defect pocket next to the Co–N4 reference. Stronger
epoxide binding (more negative $E_\text{ads}$) with moderate CO₂ binding is the
Lewis-acid descriptor of an active cycloaddition site.

## What to check before writing it up

- Formation energies from DFT for the defects whose pockets look promising: a site
  that is never formed does not matter, whatever its binding energy.
- That trends in formation energy follow experimental crystallinity (boronate esters
  are more labile than β-ketoenamines).
- Simulated PXRD of the defective models against reported patterns of defective
  samples (Tutorial 4).
