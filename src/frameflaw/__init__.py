"""FrameFlaw: chemically valid defects and edge sites in covalent organic frameworks.

Typical use::

    from frameflaw import Framework, model_cof, supercell

    cof = supercell(model_cof("imine"), (1, 1, 2))      # or ase.io.read("my_cof.cif")
    fw = Framework(cof)                                  # linkages, building blocks, symmetry
    defects = fw.enumerate(["hydrolysis", "missing_linker", "missing_node"])
    for d in defects:
        print(d.label, d.multiplicity, d.atoms.get_chemical_formula())
"""

__version__ = "0.1.0.dev0"

from .analysis import pattern_similarity, pore_metrics, powder_pattern
from .build import model_cof, supercell
from .defects import Defect, DefectSpec, Framework, enumerate_defects, random_defects
from .energetics import balance, compute_formation_energies, equilibrium_fraction, formation_energy
from .linkages import LINKAGES, find_linkages, get_linkage
from .pockets import Pocket, build_site_models, find_defect_pockets, unique_pockets

__all__ = [
    "LINKAGES",
    "Defect",
    "DefectSpec",
    "Framework",
    "Pocket",
    "balance",
    "build_site_models",
    "compute_formation_energies",
    "enumerate_defects",
    "equilibrium_fraction",
    "find_defect_pockets",
    "find_linkages",
    "formation_energy",
    "get_linkage",
    "model_cof",
    "pattern_similarity",
    "pore_metrics",
    "powder_pattern",
    "random_defects",
    "supercell",
    "unique_pockets",
]
