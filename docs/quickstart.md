# Ten-minute quickstart

## 1. Load a COF and look at it

```python
from ase.io import read
from frameflaw import Framework, model_cof, supercell

cof = supercell(model_cof("imine"), (1, 1, 2))    # or read("my_cof.cif")
fw = Framework(cof)
fw.describe()
```

```text
{'formula': 'C72H48N12', 'natoms': 132, 'spacegroup': 'P6/m (175)', 'symmetry_operations': 12,
 'linkages': {'imine': 12},
 'blocks': {'node[e]': {'count': 4, 'formula': ['C9H6']}, 'linker[n]': {'count': 6, 'formula': ['C6H4N2']}},
 'layers': 2}
```

FrameFlaw found every imine bond, split the framework into building blocks at those
bonds (aldehyde-derived nodes, amine-derived linkers) and found the two layers.

## 2. Enumerate defects

```python
defects = fw.enumerate(["hydrolysis", "missing_linker", "missing_node", "stacking_fault"])
for d in defects:
    print(d.label, d.multiplicity, d.atoms.get_chemical_formula(),
          [m.get_chemical_formula() for m in d.released])
```

```text
hydrolysis-01 12 C72H50N12O []
missing_linker-n-01 6 C66H44N10O2 ['C6H8N2']
missing_node-e-01 4 C63H48N12 ['C9H6O3']
stacking_fault-AB-01 2 C72H48N12 []
...
```

Each defect is one representative of a symmetry orbit; `multiplicity` is the orbit size.
A missing linker leaves two aldehydes on the nodes and releases p-phenylenediamine.

## 3. Formation energies

```python
from frameflaw import balance
from frameflaw.energetics import compute_formation_energies, get_calculator

print(balance(fw.atoms, defects[1]))      # pristine + 2 H2O -> defect + C6H8N2
results, relaxed = compute_formation_energies(fw.atoms, defects[:3], get_calculator("mace-mp"))
```

## 4. Pockets and catalysis models

```python
from frameflaw import find_defect_pockets, build_site_models
pockets = find_defect_pockets(relaxed_defect)       # e.g. catechol O2, enol/keto O2, amine/aldehyde N1O1
models = build_site_models(relaxed_defect.atoms, pockets, ["Co"], "CO2_cycloaddition")
```

## 5. DFT

```bash
frameflaw bundle my_cof.cif --supercell 1 1 2 --code vasp -o bundle/
# copy to the cluster, add POTCARs, sbatch submit.sh, copy back
frameflaw collect bundle/
```

Next: the [concepts](concepts.md) page explains the chemistry and the energy
definitions; the tutorials go through each step with real output.
