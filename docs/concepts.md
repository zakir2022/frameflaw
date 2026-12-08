# Concepts

## Linkages and how they break

FrameFlaw recognises linkages from element and connectivity rules on the periodic bond
graph, so it works on any CIF, not only on structures it built. Every broken bond is
labelled `(e, n)`: `e` is the end that came from the electrophilic monomer (aldehyde,
boronic acid, nitrile trimer), `n` the end from the nucleophilic monomer (amine, catechol,
aryl).

| Linkage | Bond that breaks | Left on the e side | Left on the n side | Reference |
|---|---|---|---|---|
| imine (also hydrazone, azine) | C(H)=N | –CHO (aldehyde) | –NH₂ (amine; –NH–NH₂ for hydrazones) | H₂O |
| β-ketoenamine | C(H)–N(H) | =CH–OH (enol, H-bonded to the keto O) | –NH₂ | H₂O |
| boronate ester | both B–O of the dioxaborole | –B(OH)₂ | catechol –OH, –OH | 2 H₂O |
| triazine (CTF) | C(ring)–C(aryl) | C–H on the triazine | –C≡N (unreacted nitrile); aryl C–H where a nitrile has no room | HCN (+ H₂) |

Hydrolysable linkages add exactly one water per broken bond. Triazine formation is
irreversible, so triazines are never "hydrolysed"; they only appear in missing-node or
missing-linker defects, where nitriles are left behind.

The terminal groups are placed along the broken bond with standard bond lengths; the
hydrogens of –OH and –NH₂ go in the local molecular plane, on the least crowded side.

## Building blocks

Cutting every linkage bond splits the framework into building blocks. Blocks with three
or more connections are **nodes**, blocks with two are **linkers**; `side` says which
monomer they came from (`e` or `n`). For C3 + C3 COFs (e.g. TAPB–TFB) both blocks are
nodes, and `side` tells them apart.

## Defect types

`hydrolysis`
: One linkage breaks and both ends stay. The two ends are pushed apart (by
  `Linkage.opening`, 2.2–3.6 Å, fading over eight bonds) so the new terminal groups do
  not clash, then capped. Nothing is released; one water is consumed per bond.

`missing_linker`, `missing_node`
: One building block is removed. Its partners are capped and the block itself is
  released as the fully capped monomer (p-phenylenediamine, triformylbenzene,
  benzenetriboronic acid, ...).

`edge`
: A stripe of building blocks along one cell axis is removed, cutting each layer into
  ribbons with two edges. Stripes that would leave isolated molecules are skipped. Use a
  supercell so that the gap is at least 10 Å.

`stacking_fault`
: One layer is shifted laterally: `AB` (staggered), `slip_a` and `slip_ab` (1.4 Å
  slips). Needs at least two layers in the cell; with exactly two, the "fault" is a
  different stacking of the whole crystal.

Several defects can be combined in one cell with {func}`frameflaw.random_defects`
(concentration series).

## Symmetry

The space-group operations of the pristine cell (spglib, `symprec=0.1` Å by default,
including the pure translations of a supercell) are turned into atom permutations. Two
candidates are equivalent when a permutation maps the atoms of one onto the other.
Only one representative per orbit is built; the orbit size is the multiplicity, and the
multiplicities of one kind add up to the number of candidates in the cell.

## Formation energy

Every defect is written as a balanced reaction, found automatically from the composition
change:

$$\text{pristine} + \textstyle\sum_r n_r\,\text{ref}_r \;\to\; \text{defect} + \textstyle\sum_m \text{monomer}_m$$

$$E_f = E_\text{defect} + \sum_m E_m - E_\text{pristine} - \sum_r n_r\,(E_r + \Delta\mu_r)$$

The references are H₂O for hydrolysable linkages and HCN for triazines. $\Delta\mu_r$
shifts a reference away from its 0 K energy (wet vs dry conditions). For hydrolysis
defects, $E_f / n_\text{bonds}$ is the hydrolysis energy per linkage bond, the number to
compare between linkage chemistries.

{func}`frameflaw.equilibrium_fraction` turns formation energies and multiplicities into
Boltzmann populations at a synthesis temperature. This is a qualitative crystallinity
indicator, not a kinetic model.

## ML first, DFT second

Universal ML potentials (MACE-MP-0 by default) relax thousands of defect cells on a
laptop or desktop GPU. Use them to rank and pre-relax; then compute the symmetry-unique
defects that matter with DFT through a job bundle ({doc}`cluster`). ML potentials are
least reliable for open-shell metal sites, so catalytic-site energies always come from DFT.

## Pockets

Breaking a linkage leaves donor groups next to each other: amine/aldehyde pairs (imine),
enol/keto O,O pairs like acetylacetonate (β-ketoenamine), catechols (boronate) and
nitriles (triazine). {func}`frameflaw.find_defect_pockets` finds positions where a metal
binds two or three donors, with clearance checks, and records which O–H protons a metal
would displace. {func}`frameflaw.build_site_models` metalates them and adds the reaction
intermediates and spin states from the shared `reticore` library, exactly as for ideal
sites. Relax a defect before searching for pockets: idealised starting geometries keep
donors too far apart.
