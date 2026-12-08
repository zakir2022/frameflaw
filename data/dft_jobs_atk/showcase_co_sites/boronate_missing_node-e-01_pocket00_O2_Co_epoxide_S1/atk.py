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
             'H',
             'H',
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
                   'Hydrogen',
                   'Hydrogen',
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
 'positions': [[9.45988026, 6.8544406, 6.82349276],
               [9.45502562, 5.46379248, 6.82347843],
               [8.51615857, 4.92160738, 6.82349146],
               [8.14888884, 7.61115986, 6.82352665],
               [4.66832852, 10.4507192, 6.82362499],
               [3.9491473, 9.20476133, 6.8236268],
               [6.71127732, 9.25971211, 6.8235722],
               [6.00230815, 8.03144568, 6.82357372],
               [6.05591736, 10.47482022, 6.82359766],
               [4.62232056, 7.9911635, 6.82360052],
               [6.60192694, 11.4175701, 6.82359663],
               [4.0790772, 7.04681821, 6.82360184],
               [4.04745168, 11.6657447, 6.82365001],
               [2.58648027, 9.13466139, 6.82365304],
               [8.05658894, 9.02424638, 6.82354288],
               [6.87910002, 6.98428671, 6.82354526],
               [10.66193243, 4.77292298, 6.82344726],
               [11.86869649, 5.46404318, 6.82343046],
               [12.8076753, 4.92205288, 6.82340597],
               [10.66209001, 3.25921181, 6.82343154],
               [-0.70760948, 17.26856786, 6.82380264],
               [0.73101172, 17.26871991, 6.8237737],
               [9.95320703, 1.18992669, 6.82342459],
               [11.37140133, 1.19007667, 6.82339607],
               [9.22857164, 0.01481663, 6.82342659],
               [12.09627958, 0.01510953, 6.82336964],
               [8.1391231, 0.01629847, 6.8234485],
               [13.18572989, 0.01682254, 6.82334799],
               [-1.4494145, 16.12336049, 6.82380539],
               [1.47305319, 16.12366462, 6.82374723],
               [9.48446987, 2.47273441, 6.82344705],
               [11.83987213, 2.47297886, 6.82340017],
               [11.86355342, 6.85469019, 6.82344464],
               [10.6616436, 7.55421677, 6.82347607],
               [10.66153101, 8.63839332, 6.82348703],
               [13.17438616, 7.61168105, 6.82342639],
               [-3.92407177, 9.2039449, 6.82378343],
               [-4.64351293, 10.44975271, 6.8238106],
               [15.32088336, 8.03241283, 6.82338786],
               [14.61165496, 9.26053221, 6.82341487],
               [-4.59699748, 7.99020614, 6.82378447],
               [-6.03110599, 10.47356638, 6.82383845],
               [-4.05355424, 7.04597317, 6.82376372],
               [-6.57731138, 11.4162012, 6.82385907],
               [-2.56139153, 9.13412649, 6.82375554],
               [-4.02288839, 11.66490645, 6.82381076],
               [14.44430653, 6.98507187, 6.82339479],
               [13.26639357, 9.02478756, 6.82343915],
               [1.22058962, 11.61025283, 3.40988553],
               [1.22210558, 13.00651548, 3.4098999],
               [2.16083529, 13.54862239, 3.40988684],
               [2.53697806, 10.85041639, 3.40985148],
               [9.45972232, 6.85452754, 3.40967239],
               [9.45543831, 5.46410568, 3.40965812],
               [8.51663025, 4.92195417, 3.40967133],
               [8.14927214, 7.6109348, 3.40970646],
               [4.69603343, 10.42459951, 3.4098042],
               [3.98561824, 9.19383071, 3.40980554],
               [6.70959243, 9.26519752, 3.4097521],
               [5.99671025, 8.03015499, 3.40975357],
               [6.07524484, 10.49638265, 3.40977735],
               [4.6133143, 7.96363583, 3.40978042],
               [6.61228873, 11.44276499, 3.40977647],
               [4.06243938, 7.02523705, 3.40978176],
               [3.81144569, 11.46603353, 3.40983249],
               [2.64136554, 9.43890938, 3.40983497],
               [8.05096413, 9.02609844, 3.40972288],
               [6.8746794, 6.9882247, 3.40972528],
               [0.0120025, 13.70308509, 3.4099313],
               [-1.19795654, 13.00626531, 3.40994819],
               [-2.13679816, 13.54817607, 3.40997239],
               [0.01184474, 15.22302642, 3.40994683],
               [10.66186456, 4.77285411, 3.40962705],
               [11.86814731, 5.46435648, 3.40961017],
               [12.80706753, 4.92239959, 3.40958586],
               [10.66202134, 3.25976782, 3.40961141],
               [-0.69891641, 17.30573567, 3.40998253],
               [0.72217242, 17.30588238, 3.40995423],
               [9.94922524, 1.18583563, 3.40960429],
               [11.37524804, 1.18598398, 3.40957587],
               [9.20016761, 0.02088315, 3.40960726],
               [12.12454997, 0.02118717, 3.40954895],
               [8.11204865, 0.01278631, 3.40962878],
               [13.21266719, 0.01331572, 3.40952721],
               [-1.15852848, 16.01894092, 3.40997845],
               [1.18205256, 16.01918347, 3.40993183],
               [9.48560753, 2.46704974, 3.40962675],
               [11.83860054, 2.46729367, 3.40957992],
               [-1.19615037, 11.61000104, 3.40993369],
               [0.01229226, 10.91055519, 3.40990247],
               [0.01240481, 9.82653997, 3.40989128],
               [-2.51238072, 10.84989249, 3.40995205],
               [11.86357505, 6.85477683, 3.40962448],
               [10.6615756, 7.55369639, 3.40965571],
               [10.66146325, 8.63780474, 3.4096669],
               [13.17386786, 7.61145603, 3.40960632],
               [-3.96067784, 9.19300549, 3.40996398],
               [-4.67134819, 10.42362638, 3.40999069],
               [15.32634113, 8.03112452, 3.40956772],
               [14.61320514, 9.26601894, 3.40959467],
               [-4.5881166, 7.96268016, 3.40996374],
               [-6.05057447, 10.49512263, 3.41001894],
               [-4.03704875, 7.02439684, 3.40994302],
               [-6.58781479, 11.44139498, 3.41003938],
               [-2.6164759, 9.43836321, 3.40993965],
               [-3.78697652, 11.46524477, 3.40998388],
               [14.44858994, 6.98901041, 3.40957445],
               [13.27188197, 9.02664058, 3.40961888],
               [-0.91949867, 15.30938176, 6.8237867],
               [0.94330541, 15.30957394, 6.82374921],
               [-2.12142287, 10.00003768, 6.8237556],
               [-3.0529914, 11.61317629, 6.82379107],
               [2.13427252, 11.08286778, 6.82368217],
               [0.4454218, 12.05769252, 6.82372594],
               [-0.43740658, 12.98863625, 7.45598996],
               [-0.80229994, 12.35652767, 6.19151712],
               [-0.31635923, 14.09851164, 7.38581753],
               [-1.11298923, 12.71833595, 8.30565215],
               [-0.90618686, 13.07674708, 5.34187513],
               [-1.70281686, 11.69657139, 6.26170975]],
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
