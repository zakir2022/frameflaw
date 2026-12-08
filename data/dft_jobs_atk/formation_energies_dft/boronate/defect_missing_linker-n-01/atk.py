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
             'H',
             'O',
             'H',
             'O',
             'H',
             'O',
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
                   'Hydrogen',
                   'Oxygen',
                   'Hydrogen',
                   'Oxygen',
                   'Hydrogen',
                   'Oxygen',
                   'Hydrogen'],
 'positions': [[1.2320766, 11.6036255, 6.82370553],
               [1.21043267, 13.00277466, 6.82372037],
               [2.12571531, 13.5884722, 6.82370811],
               [2.57894833, 10.82619712, 6.82367067],
               [9.44192699, 6.86480381, 6.82349322],
               [9.46357058, 5.46565261, 6.82347828],
               [8.54828858, 4.87995627, 6.82349042],
               [8.0950565, 7.64223271, 6.82352802],
               [0.00120019, 13.69916249, 6.82375154],
               [-1.20874828, 13.01249809, 6.82376884],
               [-2.14688853, 13.55400427, 6.82379272],
               [0.01047504, 15.21507202, 6.82376693],
               [10.67280403, 4.76926509, 6.82344699],
               [11.88275053, 5.45593107, 6.82343],
               [12.82089305, 4.91442345, 6.82340571],
               [10.66352899, 3.25335762, 6.82343154],
               [-0.70008881, 17.28996289, 6.82380262],
               [0.72396253, 17.29023841, 6.82377416],
               [9.95003936, 1.17818455, 6.8234244],
               [11.3740909, 1.17846673, 6.82339601],
               [9.20483889, 0.01215326, 6.82342717],
               [12.120019, 0.01288776, 6.82336916],
               [8.11754379, 0.01194335, 6.82344887],
               [13.20730742, 0.01309497, 6.82334746],
               [-1.16442679, 16.00850806, 6.8237985],
               [1.18754803, 16.00808037, 6.8237517],
               [9.48645536, 2.46034842, 6.8234468],
               [11.83843139, 2.45992061, 6.82339993],
               [-1.1981537, 11.62132147, 6.82375411],
               [0.0096968, 10.92254164, 6.82372286],
               [-0.03966495, 9.83702427, 6.82371257],
               [-2.50617396, 10.85506643, 6.82377221],
               [11.87215701, 6.84710594, 6.82344453],
               [10.6643078, 7.54588645, 6.82347581],
               [10.7136684, 8.63140442, 6.82348596],
               [13.18017782, 7.61336227, 6.82342648],
               [-3.94623788, 9.19927858, 6.82378369],
               [-4.65826948, 10.43253839, 6.82381082],
               [15.33227363, 8.03588917, 6.82338785],
               [14.62024164, 9.26915061, 6.82341466],
               [-4.58318873, 7.97076891, 6.82378385],
               [-6.04067832, 10.49544756, 6.82383888],
               [-4.03953413, 7.02915229, 6.82376331],
               [-6.58433327, 11.43706562, 6.82385945],
               [-2.60410873, 9.43916365, 6.8237596],
               [-3.78088876, 11.47557618, 6.82380402],
               [14.45489288, 6.99285234, 6.82339455],
               [13.27811265, 9.02926453, 6.82343892],
               [1.21191181, 11.61526038, 3.40988574],
               [1.21356674, 13.00709432, 3.4099001],
               [2.15191407, 13.5500421, 3.40988706],
               [2.52938401, 10.85480084, 3.40985166],
               [9.46195609, 6.85323721, 3.40967236],
               [9.46030161, 5.46140519, 3.40965809],
               [8.52195395, 4.91845629, 3.40967118],
               [8.14448334, 7.61369867, 3.40970648],
               [4.68332292, 10.43384069, 3.40980448],
               [3.97125808, 9.20021568, 3.40980592],
               [6.70260885, 9.26828515, 3.40975225],
               [5.99054713, 8.0346581, 3.4097537],
               [6.06488819, 10.49540625, 3.40977751],
               [4.60897743, 7.97309033, 3.40978059],
               [6.60809168, 11.43648694, 3.40977652],
               [4.06577652, 7.03201268, 3.40978177],
               [3.80418303, 11.47440834, 3.40983274],
               [2.63048061, 9.44100821, 3.4098352],
               [8.04338717, 9.02748984, 3.40972305],
               [6.86968464, 6.99408966, 3.40972549],
               [0.00734163, 13.70079067, 3.40993128],
               [-1.19766651, 13.00609795, 3.40994814],
               [-2.1366978, 13.54811797, 3.40997238],
               [0.01039103, 15.21584736, 3.40994685],
               [10.66652492, 4.76770783, 3.40962688],
               [11.87153395, 5.46240115, 3.40961012],
               [12.81056576, 4.92038053, 3.40958576],
               [10.6634767, 3.25265029, 3.40961134],
               [-0.70081171, 17.29115538, 3.40998235],
               [0.72379441, 17.29076222, 3.40995401],
               [9.95007224, 1.17773493, 3.40960416],
               [11.37467805, 1.17734557, 3.40957582],
               [9.20337178, 0.01276389, 3.40960706],
               [12.1213504, 0.01234374, 3.40954892],
               [8.11600256, 0.0123534, 3.40962876],
               [13.20871189, 0.01275511, 3.40952731],
               [-1.16507132, 16.00987238, 3.40997849],
               [1.18703281, 16.00885111, 3.40993158],
               [9.48683501, 2.45964894, 3.40962662],
               [11.83893908, 2.45862613, 3.40957985],
               [-1.19649545, 11.61518411, 3.4099337],
               [0.00752138, 10.91766126, 3.40990254],
               [0.00671274, 9.83355402, 3.40989149],
               [-2.5068908, 10.85474247, 3.40995203],
               [11.87036354, 6.85331466, 3.4096244],
               [10.66634629, 7.55083828, 3.40965557],
               [10.66715533, 8.63494445, 3.40966676],
               [13.18075881, 7.61375576, 3.40960613],
               [-3.94677615, 9.19915858, 3.4099637],
               [-4.65967232, 10.43256203, 3.40999062],
               [15.33353868, 8.03593668, 3.40956769],
               [14.62064446, 9.26934196, 3.40959449],
               [-4.58206004, 7.96987925, 3.4099637],
               [-6.04194154, 10.49640539, 3.41001881],
               [-4.03854053, 7.02809981, 3.40994309],
               [-6.5854629, 11.43818903, 3.41003932],
               [-2.60503624, 9.43921949, 3.40993941],
               [-3.78239625, 11.47544608, 3.40998383],
               [14.45626378, 6.99305329, 3.40957429],
               [13.27890368, 9.02927905, 3.40961871],
               [3.78971775, 11.46419805, 6.823653],
               [3.75462232, 12.43042071, 6.82366374],
               [2.63208788, 9.45864508, 6.82365547],
               [1.77786575, 9.00575389, 6.82366782],
               [8.04191352, 9.00978154, 6.82354305],
               [8.89613985, 9.46267543, 6.82353073],
               [6.88428519, 7.00422796, 6.82354547],
               [6.91938117, 6.03800975, 6.82353482]],
 'cell': [[21.29786974, 0.00221096, -0.00042423],
          [-10.65084961, 18.44339076, 0.00040219],
          [0.00013601, -7.035e-05, 6.82764034]],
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
