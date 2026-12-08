# QuantumATK job written by reticore. Run: atkpython atk.py > atk.log
# (or mpiexec -n N atkpython atk.py). Results: atk_result.json
SETTINGS = {'basis': 'Medium',
 'density_mesh_cutoff_ha': 105.0,
 'pw_cutoff_ha': 40.0,
 'smearing_ev': 0.05,
 'scf_tolerance': 1e-05,
 'scf_max_steps': 200,
 'scf_damping': 0.1,
 'fmax': 0.03,
 'max_steps': 300,
 'symbols': ['C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'H',
             'H',
             'N',
             'N',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'H',
             'H',
             'N',
             'N',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'H',
             'H',
             'N',
             'N',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'H',
             'H',
             'N',
             'N',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'H',
             'C',
             'H',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'H',
             'H',
             'N',
             'N',
             'O',
             'O'],
 'element_names': ['Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Nitrogen',
                   'Nitrogen',
                   'Oxygen',
                   'Oxygen'],
 'positions': [[1.0247092, 11.93109415, 0.01708277],
               [1.37487965, 13.28755999, 0.01706112],
               [2.42323721, 13.58443981, 0.01704694],
               [2.08464819, 10.88039326, 0.01708666],
               [1.68442989, 9.84007002, 0.01710458],
               [10.18979209, 7.44568082, 0.0170542],
               [9.83961985, 6.08921063, 0.01707589],
               [8.79126381, 5.79233392, 0.01709009],
               [9.12981633, 8.49636998, 0.01705034],
               [9.53007111, 9.53670724, 0.01703244],
               [0.38021222, 14.2818592, 0.01705738],
               [-0.97256065, 13.91092929, 0.01707551],
               [-1.73715044, 14.68512674, 0.01707253],
               [0.72238524, 15.70808221, 0.01703482],
               [1.80182023, 15.94246339, 0.01702121],
               [10.83428798, 5.09491501, 0.01707961],
               [12.18706207, 5.46584306, 0.01706148],
               [12.95165022, 4.69164676, 0.0170645],
               [10.492115, 3.66869111, 0.01710218],
               [9.41268012, 3.43430967, 0.01711584],
               [-0.0510774, 17.96931147, 0.01701188],
               [11.26557763, 1.4074611, 0.01712517],
               [-1.23574146, 18.75140798, 0.01701289],
               [10.00898402, 0.74418667, 0.01714634],
               [1.20551583, 18.63258925, 0.01699075],
               [12.45024076, 0.62536276, 0.01712421],
               [-2.18430393, 18.21310386, 0.01702934],
               [9.09795355, 1.34041703, 0.01714716],
               [2.11654764, 18.0363562, 0.01698991],
               [13.39880444, 1.16366928, 0.01710772],
               [-0.19134398, 16.61446261, 0.01703146],
               [11.40584488, 2.76231112, 0.01710552],
               [-1.34214157, 12.55411054, 0.01709742],
               [-0.33006288, 11.57936283, 0.01710071],
               [-0.61671186, 10.5302814, 0.01711765],
               [-2.74968196, 12.13900213, 0.01711666],
               [-3.49299451, 12.95677524, 0.01711288],
               [12.55664085, 6.82266461, 0.01703962],
               [11.54456513, 7.797408, 0.0170363],
               [11.83121218, 8.84649211, 0.01701936],
               [13.96418234, 7.23777022, 0.01702035],
               [14.70749509, 6.41999805, 0.01702413],
               [-4.32952295, 10.34137227, 0.01715628],
               [15.54402361, 9.03540009, 0.01698079],
               [-4.41588133, 8.92419782, 0.01717621],
               [16.74930896, 8.28255881, 0.01697922],
               [-5.53480686, 11.09421566, 0.01715786],
               [15.63038017, 10.45257571, 0.01696086],
               [-3.47531137, 8.37202404, 0.0171745],
               [16.69087942, 7.19541254, 0.01699443],
               [-5.47637988, 12.18135976, 0.01714262],
               [14.68981227, 11.00474901, 0.01696256],
               [-3.0852647, 10.8965517, 0.01713663],
               [14.29976484, 8.48022249, 0.01700033],
               [1.00295983, 11.92248929, 3.61824522],
               [1.36172599, 13.27855409, 3.61822333],
               [2.41663918, 13.54407922, 3.61820966],
               [2.06321517, 10.9074638, 3.61824858],
               [1.72195978, 9.85593607, 3.61826607],
               [10.21161109, 7.45438198, 3.61821591],
               [9.85284496, 6.09831484, 3.6182377],
               [8.79793125, 5.8327912, 3.61825148],
               [9.15135251, 8.46940547, 3.61821258],
               [9.49261057, 9.52093408, 3.61819508],
               [4.40992693, 10.44913622, 3.61823192],
               [6.80464357, 8.92773324, 3.61822912],
               [5.68282445, 11.08469057, 3.61821097],
               [6.85156481, 10.35043269, 3.61820955],
               [4.36300599, 9.02643748, 3.6182515],
               [5.53174566, 8.29218055, 3.6182501],
               [5.69486391, 12.17544962, 3.61819622],
               [7.82314216, 10.84349502, 3.61819347],
               [3.39142816, 8.53337515, 3.61826768],
               [5.51970647, 7.20142043, 3.61826494],
               [3.30337206, 11.24265972, 3.61823204],
               [7.91120029, 8.1342121, 3.61822916],
               [0.37754657, 14.28169544, 3.61821948],
               [-0.9763475, 13.91257325, 3.61823763],
               [-1.73303464, 14.69358282, 3.61823433],
               [0.72763941, 15.70504268, 3.61819688],
               [1.8059688, 15.94249485, 3.61818319],
               [10.83702307, 5.09517506, 3.61824165],
               [12.19091767, 5.46429658, 3.61822357],
               [12.9476052, 4.68328798, 3.61822666],
               [10.48693009, 3.67182918, 3.61826431],
               [9.40860172, 3.43437576, 3.61827791],
               [-0.04844923, 17.96833285, 3.61817396],
               [11.26302003, 1.40853697, 3.61828717],
               [-1.23483858, 18.74925427, 3.6181749],
               [10.00787329, 0.74226244, 3.6183084],
               [1.2066963, 18.6346102, 3.6181527],
               [12.4494078, 0.62761368, 3.61828622],
               [-2.18379111, 18.2112482, 3.61819132],
               [9.09653104, 1.33839428, 3.61830914],
               [2.11803987, 18.03847601, 3.61815187],
               [13.3983625, 1.16562288, 3.61826967],
               [-0.18330939, 16.61382323, 3.6181935],
               [11.39788045, 2.76304597, 3.61826763],
               [-1.35386874, 12.55858484, 3.61825956],
               [-0.35701915, 11.57158568, 3.61826313],
               [-0.65455527, 10.52535438, 3.61828009],
               [-2.7609683, 12.14774424, 3.61827863],
               [-3.50693616, 12.96164857, 3.61827502],
               [12.56843762, 6.81828644, 3.61820161],
               [11.57158969, 7.8052819, 3.61819801],
               [11.86912573, 8.85151699, 3.61818099],
               [13.97553847, 7.22912247, 3.61818242],
               [14.72150613, 6.41522197, 3.61818611],
               [-4.33135808, 10.34205315, 3.61831826],
               [15.54592821, 9.03481714, 3.61814275],
               [-4.41442978, 8.92402025, 3.61833822],
               [16.75114509, 8.28193316, 3.61814115],
               [-5.53657557, 11.09493925, 3.61831984],
               [15.62900058, 10.45284859, 3.61812288],
               [-3.47418914, 8.37091329, 3.61833656],
               [16.69074426, 7.19457938, 3.61815649],
               [-5.47617374, 12.18228964, 3.61830461],
               [14.68875984, 11.00595719, 3.61812454],
               [-3.09127951, 10.90390584, 3.6182987],
               [14.30585115, 8.47296804, 3.61816248],
               [3.28939111, 11.08728503, 0.01707221],
               [7.92514298, 8.28949432, 0.01706484]],
 'cell': [[22.38116406, 0.00200334, -0.00021748],
          [-11.19231697, 19.38165498, -0.00015248],
          [6.998e-05, 9.707e-05, 7.2023241]],
 'periodic': True,
 'kpts': [2, 2, 4],
 'mode': 'lcao',
 'functional': 'PBE',
 'task': 'relax',
 'spin': False,
 'scaled_spins': [0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0],
 'unpaired': None,
 'hubbard': {},
 'hubbard_shell_index': {},
 'dispersion': True,
 'charge': 0,
 'fixed': [],
 'band_gap': False,
 'structure_from': None,
 'slab': False,
 'band_gap_kpoints': None}
SETTINGS['positions'] = __import__('numpy').array(SETTINGS['positions'])
SETTINGS['cell'] = SETTINGS['cell'] and __import__('numpy').array(SETTINGS['cell'])
SETTINGS['fixed'] = SETTINGS['fixed'] or []

"""Runner part of a reticore QuantumATK job script (run with ``atkpython``).

reticore writes ``atk.py`` as ``SETTINGS = {...}`` followed by this file. It is
plain atkpython: it builds the configuration, the LCAO or plane-wave
calculator (PBE or HSE06, spin, DFT+U, D3), relaxes or runs an SCF, and
writes ``atk_result.json`` (energy in eV, forces, moments, convergence) for
reticore to parse. Calls whose spelling changed between QuantumATK versions
go through small helpers that try the known spellings and log which one
worked (``atk_api.log``); run ``smoke_test.py`` once on a new installation.
"""

import json
import math
import time
import traceback

S = SETTINGS
_API_LOG = []


def _log(msg):
    _API_LOG.append(msg)
    print("[reticore] " + msg)


def _first(label, *options):
    """Return the first option (a zero-argument callable) that does not raise."""
    errors = []
    for k, opt in enumerate(options):
        try:
            out = opt()
            _log("%s: variant %d ok" % (label, k))
            return out
        except Exception as e:  # noqa: BLE001 - version differences
            errors.append("variant %d: %s" % (k, e))
    raise RuntimeError("%s failed in every known spelling:\n  " % label + "\n  ".join(errors))


def _element(symbol, name):
    el = getattr(PeriodicTable, name, None)
    if el is not None:
        return el
    for attr in dir(PeriodicTable):
        cand = getattr(PeriodicTable, attr)
        try:
            if cand.symbol() == symbol:
                return cand
        except Exception:
            pass
    raise KeyError("QuantumATK has no element %s (%s)" % (name, symbol))


# --------------------------------------------------------------------- structure
if S.get("structure_from"):
    # continue from an earlier step's relaxed structure (e.g. ../atk_relax/atk_result.json)
    import os

    if os.path.exists(S["structure_from"]):
        with open(S["structure_from"]) as fh:
            prev = json.load(fh)
        if prev.get("positions") and prev.get("converged"):
            S["positions"] = __import__("numpy").array(prev["positions"])
            if prev.get("cell") is not None:
                S["cell"] = __import__("numpy").array(prev["cell"])
            print("[reticore] structure taken from " + S["structure_from"])
        else:
            raise RuntimeError(S["structure_from"] + " is not a converged run")
elements = [_element(s, n) for s, n in zip(S["symbols"], S["element_names"])]
coords = S["positions"] * Angstrom
if S["periodic"]:
    cell = S["cell"]
    lattice = UnitCell(cell[0] * Angstrom, cell[1] * Angstrom, cell[2] * Angstrom)
    configuration = BulkConfiguration(
        bravais_lattice=lattice, elements=elements, cartesian_coordinates=coords
    )
else:
    configuration = MoleculeConfiguration(elements=elements, cartesian_coordinates=coords)

# --------------------------------------------------------------------- exchange-correlation
spin = S["spin"]
functional = S["functional"].upper()
hubbard = S["hubbard"]  # {symbol: U in eV}, Dudarev U_eff on the d (or f) shell


def _xc():
    if functional == "HSE06":
        return _first(
            "HSE06 exchange-correlation",
            lambda: SHybridGGA.HSE06 if spin else HybridGGA.HSE06,
            lambda: ExchangeCorrelation(
                exchange=HSE06Exchange, correlation=PerdewBurkeErnzerhofCorrelation,
                number_of_spins=2 if spin else 1),
            lambda: HybridGGA.HSE06,
        )
    if hubbard:
        return _first(
            "PBE+U exchange-correlation",
            lambda: ExchangeCorrelation(
                exchange=PerdewBurkeErnzerhofExchange,
                correlation=PerdewBurkeErnzerhofCorrelation,
                hubbard_term=Dual, number_of_spins=2 if spin else 1),
            lambda: (SGGA.PBE if spin else GGA.PBE)(hubbard_term=Dual),
        )
    return SGGA.PBE if spin else GGA.PBE


exchange_correlation = _xc()

# --------------------------------------------------------------------- numerical settings
na, nb, nc = S["kpts"]
k_point_sampling = MonkhorstPackGrid(na=na, nb=nb, nc=nc)
occupation = _first(
    "occupation method",
    lambda: GaussianSmearing(S["smearing_ev"] * eV),
    lambda: FermiDirac(S["smearing_ev"] * eV),
)
if S["mode"] == "lcao":
    numerical_accuracy_parameters = NumericalAccuracyParameters(
        density_mesh_cutoff=S["density_mesh_cutoff_ha"] * Hartree,
        k_point_sampling=k_point_sampling,
        occupation_method=occupation,
    )
else:
    numerical_accuracy_parameters = _first(
        "plane-wave numerical accuracy",
        lambda: NumericalAccuracyParameters(
            k_point_sampling=k_point_sampling, occupation_method=occupation,
            wave_function_cutoff=S["pw_cutoff_ha"] * Hartree),
        lambda: NumericalAccuracyParameters(
            k_point_sampling=k_point_sampling, occupation_method=occupation),
    )
iteration_control_parameters = IterationControlParameters(
    tolerance=S["scf_tolerance"], max_steps=S["scf_max_steps"],
    damping_factor=S["scf_damping"],
)


def _basis_with_u(basis_set):
    """LCAO basis set with U_eff on the d shell of each element in ``hubbard``."""
    if not hubbard:
        return basis_set
    sym_of = {}
    for el in set(elements):
        sym_of[el] = el.symbol()
    shell_indices, atom_u = {}, {}
    for el, sym in sym_of.items():
        if sym in hubbard:
            shell_indices[el] = [S["hubbard_shell_index"].get(sym, 3)]
    for i, sym in enumerate(S["symbols"]):
        if sym in hubbard:
            atom_u[i] = hubbard[sym] * eV
    u_list = [atom_u.get(i, 0.0 * eV) for i in range(len(S["symbols"]))]

    def local(values):
        global configuration
        cfg, new_basis = createLocalDFTUBasisSet(
            configuration=configuration, basis_set=basis_set,
            shell_indices=shell_indices, atom_u_values=values)
        configuration = cfg
        return new_basis

    return _first("DFT+U basis set", lambda: local(atom_u), lambda: local(u_list))


def _dispersion():
    if not S["dispersion"]:
        return None
    return _first(
        "D3(BJ) dispersion",
        lambda: GrimmeDFTD3(exchange_correlation=exchange_correlation, damping="BJ"),
        lambda: GrimmeDFTD3(exchange_correlation=exchange_correlation),
        lambda: GrimmeDFTD3(),
    )


def _slab_poisson_solver():
    """Slab along z: Neumann (zero field) at both vacuum ends, the QuantumATK
    counterpart of a dipole correction. None for bulk or when unavailable."""
    if not S.get("slab"):
        return None
    try:
        return _first(
            "slab Poisson solver (Neumann along z)",
            lambda: MultigridSolver(boundary_conditions=[
                [PeriodicBoundaryCondition(), PeriodicBoundaryCondition()],
                [PeriodicBoundaryCondition(), PeriodicBoundaryCondition()],
                [NeumannBoundaryCondition(), NeumannBoundaryCondition()]]),
            lambda: MultigridSolver(boundary_conditions=[
                [PeriodicBoundaryCondition, PeriodicBoundaryCondition],
                [PeriodicBoundaryCondition, PeriodicBoundaryCondition],
                [NeumannBoundaryCondition, NeumannBoundaryCondition]]),
        )
    except RuntimeError as e:
        _log("no slab boundary conditions, running fully periodic: %s" % e)
        return None


def _calculator():
    disp = _dispersion()
    extra = {}
    if S["charge"]:
        extra["charge"] = S["charge"]
    if S["mode"] == "lcao":
        basis_set = _basis_with_u(getattr(BasisGGAPseudoDojo, S["basis"]))
        kw = dict(exchange_correlation=exchange_correlation, basis_set=basis_set,
                  numerical_accuracy_parameters=numerical_accuracy_parameters,
                  iteration_control_parameters=iteration_control_parameters, **extra)
        solver = _slab_poisson_solver()
        if solver is not None:
            kw["poisson_solver"] = solver
        if disp is None:
            return LCAOCalculator(**kw)
        return _first("LCAO calculator with dispersion",
                      lambda: LCAOCalculator(correction_extension=disp, **kw),
                      lambda: LCAOCalculator(dispersion_correction=disp, **kw))
    kw = dict(exchange_correlation=exchange_correlation,
              numerical_accuracy_parameters=numerical_accuracy_parameters,
              iteration_control_parameters=iteration_control_parameters, **extra)
    if hubbard:
        _log("DFT+U is set up for LCAO only; the plane-wave run ignores it")
    calc = _first(
        "plane-wave calculator",
        lambda: PlaneWaveCalculator(wave_function_cutoff=S["pw_cutoff_ha"] * Hartree,
                                    **dict(kw, **({"correction_extension": disp} if disp else {}))),
        lambda: PlaneWaveCalculator(**dict(kw, **({"correction_extension": disp} if disp else {}))),
        lambda: PlaneWaveCalculator(**kw),
    )
    return calc


calculator = _calculator()
initial_spin = None
if spin:
    initial_spin = InitialSpin(scaled_spins=S["scaled_spins"])
if initial_spin is not None:
    configuration.setCalculator(calculator, initial_spin=initial_spin)
else:
    configuration.setCalculator(calculator)


def _gap_from_bands(bs):
    """Gap (eV), VBM and CBM relative to the Fermi level from a Bandstructure."""
    spins = [Spin.Up, Spin.Down] if spin else [Spin.All]
    vbm, cbm = -1e9, 1e9
    for sp in spins:
        try:
            e = bs.evaluate(spin=sp).inUnitsOf(eV)
        except Exception:
            e = bs.evaluate().inUnitsOf(eV)
        try:
            ef = float(bs.fermiLevel(spin=sp).inUnitsOf(eV))
        except Exception:
            ef = float(bs.fermiLevel().inUnitsOf(eV))
        for row in e:
            for x in row:
                x = float(x) - ef
                if x <= 0.0:
                    vbm = max(vbm, x)
                else:
                    cbm = min(cbm, x)
    return cbm - vbm, vbm, cbm


def _band_gap(cfg, result):
    """Band gap on the SCF k-mesh plus any extra k-points (FrameGap band path)."""
    kpts = S["band_gap_kpoints"]
    try:
        bs = _first(
            "band structure on explicit k-points",
            lambda: Bandstructure(configuration=cfg, kpoints=kpts, bands_above_fermi_level=8),
            lambda: Bandstructure(cfg, kpoints=kpts),
        )
        gap, vbm, cbm = _gap_from_bands(bs)
        result.update(band_gap_ev=gap, vbm_ev=vbm, cbm_ev=cbm, band_gap_method="eigenvalues")
        nlsave("atk.hdf5", bs)
        return
    except Exception as e:
        result["messages"].append("band structure: %s" % e)
    try:
        dos = DensityOfStates(cfg, kpoints=k_point_sampling)
        result["band_gap_ev"] = _first("DOS band gap",
                                       lambda: float(dos.bandGap().inUnitsOf(eV)),
                                       lambda: float(dos.bandGap(spin=Spin.All).inUnitsOf(eV)))
        result["band_gap_method"] = "dos"
    except Exception as e:
        result["messages"].append("band gap: %s" % e)


# --------------------------------------------------------------------- run
result = {"code": "atk", "settings": {k: v for k, v in S.items() if k not in ("positions", "cell")},
          "converged": False, "energy_ev": None, "messages": []}
t0 = time.time()
try:
    result["version"] = _first("version", lambda: str(QuantumATK.__version__),
                               lambda: str(version))
except Exception:
    result["version"] = None
try:
    configuration.update()
    task = S["task"]
    if task in ("relax", "cellrelax"):
        constraints = []
        if S["fixed"]:
            constraints = _first("fixed-atom constraint",
                                 lambda: [FixAtomConstraints(S["fixed"])],
                                 lambda: list(S["fixed"]))
        kwargs = dict(max_forces=S["fmax"] * eV / Ang, max_steps=S["max_steps"],
                      max_step_length=0.2 * Ang, constraints=constraints,
                      trajectory_filename="atk_trajectory.hdf5",
                      optimizer_method=LBFGS(), disable_stress=(task != "cellrelax"))
        if task == "cellrelax":
            kwargs["max_stress"] = 0.1 * GPa
            kwargs.pop("disable_stress")
            if S.get("slab"):
                # in-plane cell only: keep the vacuum (c axis) fixed
                try:
                    constraints = constraints + [_first(
                        "fixed c axis (FixStrain)",
                        lambda: FixStrain(x=False, y=False, z=True),
                        lambda: FixStrain(False, False, True))]
                    kwargs["constraints"] = constraints
                except RuntimeError as e:
                    _log("cannot fix the c axis, the vacuum may change: %s" % e)
        configuration = _first("OptimizeGeometry",
                               lambda: OptimizeGeometry(configuration, **kwargs),
                               lambda: OptimizeGeometry(configuration, **{
                                   k: v for k, v in kwargs.items() if k != "disable_stress"}))
    nlsave("atk.hdf5", configuration)
    total_energy = TotalEnergy(configuration)
    nlsave("atk.hdf5", total_energy)
    result["energy_ev"] = float(total_energy.evaluate().inUnitsOf(eV))
    try:
        forces = Forces(configuration)
        f = forces.evaluate().inUnitsOf(eV / Ang)
        fmax = max(math.sqrt(sum(float(x) ** 2 for x in row)) for row in f)
        movable = [i for i in range(len(f)) if i not in set(S["fixed"] or [])]
        fmax = max(math.sqrt(sum(float(x) ** 2 for x in f[i])) for i in movable) if movable else fmax
        result["max_force"] = fmax
    except Exception as e:
        result["messages"].append("forces: %s" % e)
    if spin:
        try:
            mp = MullikenPopulation(configuration)
            up = mp.atoms(spin=Spin.Up)
            dn = mp.atoms(spin=Spin.Down)
            mom = [float(u) - float(d) for u, d in zip(up, dn)]
            result["magmoms"] = mom
            result["magnetization"] = sum(mom)
        except Exception as e:
            result["messages"].append("moments: %s" % e)
    if S.get("band_gap"):
        _band_gap(configuration, result)
    pos = configuration.cartesianCoordinates().inUnitsOf(Angstrom)
    result["positions"] = [[float(x) for x in p] for p in pos]
    if S["periodic"]:
        vec = configuration.bravaisLattice().primitiveVectors().inUnitsOf(Angstrom)
        result["cell"] = [[float(x) for x in v] for v in vec]
    result["symbols"] = S["symbols"]
    ok = result.get("max_force") is None or task == "scf" or result["max_force"] <= S["fmax"] * 1.05
    result["converged"] = bool(ok)
    if not ok:
        result["messages"].append("forces above fmax: geometry not converged")
except Exception as e:
    result["messages"].append("run failed: %s" % e)
    result["traceback"] = traceback.format_exc()
result["wall_seconds"] = time.time() - t0
result["api"] = _API_LOG
try:
    _master = processIsMaster()
except NameError:
    _master = True
if _master:
    with open("atk_result.json", "w") as fh:
        json.dump(result, fh, indent=1)
    with open("atk_api.log", "w") as fh:
        fh.write("\n".join(_API_LOG) + "\n")
