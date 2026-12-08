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
             'B',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'O',
             'O',
             'O',
             'O',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'O',
             'O',
             'O',
             'O',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'O',
             'O',
             'O',
             'O',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'O',
             'O',
             'O',
             'O',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'O',
             'O',
             'O',
             'O',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'H',
             'B',
             'C',
             'C',
             'C',
             'C',
             'C',
             'C',
             'H',
             'H',
             'O',
             'O',
             'O',
             'O',
             'O',
             'O',
             'H',
             'H',
             'Co',
             'O',
             'C',
             'C',
             'H',
             'H',
             'H',
             'H'],
 'element_names': ['Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Boron',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen',
                   'Cobalt',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen'],
 'positions': [[0.18592184, 12.20747661, 6.82373309],
               [0.20016835, 13.57067243, 6.82374647],
               [1.1141183, 14.14349144, 6.82373418],
               [1.44541809, 11.48048299, 6.82369996],
               [9.97077916, 6.55954293, 6.82347942],
               [9.92531853, 5.20250402, 6.82346649],
               [8.98784098, 4.67011276, 6.8234796],
               [8.722117, 7.28028259, 6.82351159],
               [5.38124094, 10.05829151, 6.82360707],
               [4.64554803, 8.78371224, 6.82360854],
               [7.36449178, 8.88493625, 6.82355496],
               [6.65359062, 7.65326702, 6.8235564],
               [6.76671218, 10.09720425, 6.82357923],
               [5.30479731, 7.56454864, 6.82358276],
               [7.32934018, 11.02931729, 6.82357806],
               [4.77911564, 6.61113555, 6.82358345],
               [4.86204001, 11.26324783, 6.82363121],
               [3.34245655, 8.63061089, 6.82363264],
               [8.69764371, 8.67529327, 6.82352639],
               [7.50190963, 6.60372548, 6.82352921],
               [-1.01859071, 14.20060579, 6.82377719],
               [-2.24439077, 13.61028786, 6.82379551],
               [-3.17971864, 14.15016592, 6.82381982],
               [-0.94133894, 15.63118896, 6.82379021],
               [11.14584705, 4.57419559, 6.82343569],
               [12.36613303, 5.17691198, 6.82341743],
               [13.30166361, 4.63691796, 6.82339331],
               [11.06574675, 3.14546465, 6.82342225],
               [-1.22199369, 17.68742594, 6.82381683],
               [0.17790395, 17.40534548, 6.8237861],
               [9.94709271, 1.37519154, 6.82342663],
               [11.34913208, 1.09273974, 6.82339611],
               [8.90519217, 0.49361549, 6.82343828],
               [11.87066518, -0.15883395, 6.8233722],
               [7.84910497, 0.7567946, 6.82346186],
               [12.92625384, -0.42433089, 6.82334855],
               [-1.96740779, 16.55955173, 6.82382005],
               [0.38087504, 16.09478426, 6.82376829],
               [9.74451254, 2.68410743, 6.82344415],
               [12.09615819, 2.21957064, 6.8233925],
               [-2.14245393, 12.25356126, 6.82377977],
               [-0.98736928, 11.51329956, 6.82374929],
               [-1.02625034, 10.43537791, 6.82373878],
               [-3.34254719, 11.471121, 6.82379499],
               [12.27769221, 6.5350653, 6.82343319],
               [11.12312732, 7.27767576, 6.82346411],
               [11.11523296, 8.3557445, 6.82347554],
               [13.4747549, 7.31904766, 6.82341773],
               [-4.31901639, 9.61454445, 6.8237951],
               [-5.26367695, 10.68562474, 6.82382515],
               [15.39419495, 8.10041892, 6.82338781],
               [14.44815616, 9.17317199, 6.82341708],
               [16.73848937, 8.27477688, 6.82336217],
               [14.69058949, 10.51631731, 6.82342647],
               [17.4965614, 7.49350825, 6.82333902],
               [13.93425611, 11.29918599, 6.8234493],
               [-3.08265147, 10.09433306, 6.82377498],
               [-4.65967626, 11.89529638, 6.82382557],
               [14.79192136, 6.88987703, 6.82338667],
               [13.2134137, 8.69386573, 6.8234366],
               [1.22234728, 11.60923718, 3.40988553],
               [1.22228411, 13.00277845, 3.40989988],
               [2.16058193, 13.54664531, 3.40988683],
               [2.53892719, 10.84929152, 3.40985158],
               [9.46030953, 6.85418834, 3.40967238],
               [9.45486884, 5.46301179, 3.4096583],
               [8.51523475, 4.92320146, 3.40967126],
               [8.15042875, 7.61026692, 3.40970626],
               [4.69556777, 10.42377178, 3.40980407],
               [3.98610243, 9.194647, 3.40980565],
               [6.70778774, 9.26435624, 3.40975215],
               [5.99653836, 8.03213868, 3.4097537],
               [6.07535621, 10.49352258, 3.40977726],
               [4.61584621, 7.9649704, 3.40978043],
               [6.61669243, 11.43710962, 3.40977627],
               [4.06953945, 7.02425214, 3.40978171],
               [3.81280604, 11.4663571, 3.40983257],
               [2.64176524, 9.43756851, 3.40983511],
               [8.04939895, 9.02278088, 3.40972286],
               [6.87676965, 6.99123987, 3.40972533],
               [0.01631711, 13.69522227, 3.40993103],
               [-1.18784545, 13.00042918, 3.40994782],
               [-2.12635579, 13.54214804, 3.4099723],
               [0.032707, 15.21107913, 3.40994634],
               [10.65978876, 4.76994025, 3.40962708],
               [11.86401257, 5.46674222, 3.40961022],
               [12.80268037, 4.92493237, 3.40958604],
               [10.65194158, 3.256155, 3.4096116],
               [-0.68763282, 17.28722996, 3.40998206],
               [0.73314734, 17.29281133, 3.40995376],
               [9.95199732, 1.17584635, 3.40960398],
               [11.37362088, 1.18120596, 3.40957578],
               [9.21140806, 0.00646084, 3.4096068],
               [12.12669773, 0.01856593, 3.40954883],
               [8.12459563, -0.00428771, 3.40962838],
               [13.21387676, 0.02662035, 3.40952726],
               [-1.1468359, 16.00021803, 3.409978],
               [1.20302194, 16.01178383, 3.40993136],
               [9.48100976, 2.45651488, 3.40962666],
               [11.83112127, 2.4666632, 3.40958004],
               [-1.18718473, 11.61019651, 3.40993362],
               [0.01561785, 10.91227011, 3.40990255],
               [0.01398923, 9.82774696, 3.40989134],
               [-2.49159894, 10.83780338, 3.40995163],
               [11.86506252, 6.85803245, 3.40962459],
               [10.66223761, 7.55473865, 3.40965567],
               [10.65968621, 8.63838942, 3.40966702],
               [13.17195361, 7.62199294, 3.40960634],
               [-3.94387, 9.19003714, 3.40996351],
               [-4.64968443, 10.4231133, 3.40999031],
               [15.32967176, 8.03492273, 3.40956759],
               [14.62323926, 9.26861455, 3.40959439],
               [-4.58477969, 7.96213494, 3.40996361],
               [-6.0324588, 10.49260316, 3.41001857],
               [-4.04796267, 7.01669177, 3.40994322],
               [-6.56675452, 11.43907124, 3.41003902],
               [-2.59957915, 9.4239065, 3.40993917],
               [-3.76491631, 11.46448462, 3.40998355],
               [14.44539341, 6.99580244, 3.40957451],
               [13.2787044, 9.03589082, 3.40961884],
               [2.65173454, 12.10894478, 6.82368019],
               [1.50459292, 10.12156054, 6.82368397],
               [0.72117422, 9.55177488, 6.82369485],
               [2.73255794, 9.43356416, 6.82365282],
               [4.33308088, 13.19203041, 6.82365959],
               [5.02991598, 15.01327198, 6.82366429],
               [6.10623737, 15.91841423, 6.56280079],
               [4.83267888, 16.405696, 7.08453373],
               [6.35252635, 16.30599708, 5.54274134],
               [6.96663488, 16.07102525, 7.2612462],
               [4.29389757, 17.09365801, 6.38609049],
               [4.9080061, 16.85868618, 8.10459535]],
 'cell': [[21.29786974, 0.00221096, -0.00042423],
          [-10.65084961, 18.44339076, 0.00040219],
          [0.00013601, -7.035e-05, 6.82764034]],
 'periodic': True,
 'kpts': [2, 2, 4],
 'mode': 'lcao',
 'functional': 'PBE',
 'task': 'relax',
 'spin': True,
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
                  0.0,
                  0.0,
                  0.0,
                  0.3,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0,
                  0.0],
 'unpaired': 1,
 'hubbard': {'Co': 3.32},
 'hubbard_shell_index': {'Co': 3},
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
