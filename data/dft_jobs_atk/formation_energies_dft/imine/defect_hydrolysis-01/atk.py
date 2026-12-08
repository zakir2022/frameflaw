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
             'H',
             'H'],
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
                   'Hydrogen',
                   'Hydrogen'],
 'positions': [[0.24375478, 11.73900699, 0.01709309],
               [0.82572158, 13.02071821, 0.01707008],
               [1.90357291, 13.14936696, 0.01705788],
               [0.98836754, 10.48455701, 0.01710264],
               [0.37854301, 9.5622696, 0.01712134],
               [10.36066319, 7.22068046, 0.01705562],
               [9.86632224, 5.90909904, 0.01707812],
               [8.79256326, 5.74119012, 0.01709078],
               [9.47454451, 8.36830865, 0.01704875],
               [9.96200323, 9.35563545, 0.01703068],
               [5.31849785, 11.20396806, 0.01705098],
               [7.29948631, 9.22951185, 0.01705826],
               [6.68743419, 11.57483636, 0.01703263],
               [7.66088133, 10.60500864, 0.01703626],
               [4.97518318, 9.82289417, 0.01707291],
               [5.93529853, 8.85828662, 0.01707648],
               [6.94235557, 12.63623232, 0.01701586],
               [8.71208454, 10.88570108, 0.01702226],
               [3.93779184, 9.52354777, 0.01708699],
               [5.69079563, 7.79553665, 0.01709307],
               [4.36351978, 12.1469391, 0.01704758],
               [8.19972247, 8.21555308, 0.01706314],
               [-0.00290978, 14.14649367, 0.01706289],
               [-1.40097029, 14.00906883, 0.01707837],
               [-2.02561009, 14.89615341, 0.01707246],
               [0.51380214, 15.51042458, 0.01703947],
               [1.60510127, 15.664565, 0.01702678],
               [10.77039994, 4.83751423, 0.01708376],
               [12.15572466, 5.07228104, 0.01706718],
               [12.84390586, 4.23205695, 0.01707184],
               [10.34240378, 3.4488862, 0.01710665],
               [9.26093423, 3.24312266, 0.01711987],
               [-0.19754607, 17.80449863, 0.01701552],
               [11.1172013, 1.19420109, 0.01712953],
               [-1.39391078, 18.56805165, 0.01701693],
               [9.85131249, 0.55364577, 0.01715051],
               [1.06865572, 18.44256123, 0.01699461],
               [12.31404513, 0.42954772, 0.01712814],
               [-2.33697596, 18.02024897, 0.01703348],
               [8.9484703, 1.16120154, 0.01715115],
               [1.96685503, 17.82738642, 0.01699418],
               [13.25936211, 0.97357848, 0.01711156],
               [-0.34257257, 16.46719216, 0.01703487],
               [11.24937789, 2.53691081, 0.01711013],
               [-1.98500353, 12.73971347, 0.01710119],
               [-1.14057633, 11.6227906, 0.01710806],
               [-1.58187151, 10.63168333, 0.01712574],
               [-3.41402147, 12.46430577, 0.01711874],
               [-4.13328614, 13.29707732, 0.01711452],
               [12.64802016, 6.37989079, 0.01704475],
               [11.73777188, 7.44187443, 0.01703923],
               [12.11542545, 8.45908434, 0.01702186],
               [14.05882074, 6.74003511, 0.0170263],
               [14.81975191, 5.94299806, 0.01702962],
               [-4.8132928, 10.4616538, 0.01715932],
               [15.4047351, 8.76137587, 0.01698595],
               [-4.60487425, 9.05246061, 0.01717628],
               [16.70712014, 8.20368618, 0.01698071],
               [-6.11498895, 11.0196143, 0.01716449],
               [15.19765414, 10.16977535, 0.01696894],
               [-3.57316698, 8.69595674, 0.01717105],
               [16.8126155, 7.11872835, 0.01699427],
               [-6.21657958, 12.10491143, 0.01715089],
               [14.16762923, 10.52843713, 0.01697413],
               [-3.72222279, 11.22165305, 0.01713842],
               [14.30887933, 7.99766085, 0.01700707],
               [1.02060499, 11.92817178, 3.61824498],
               [1.36751003, 13.28897259, 3.61822325],
               [2.42044782, 13.5634209, 3.61820942],
               [2.08275024, 10.92154384, 3.61824818],
               [1.75697134, 9.86760402, 3.61826557],
               [10.19879625, 7.4515448, 3.61821601],
               [9.85251645, 6.09180165, 3.61823785],
               [8.80034023, 5.81769392, 3.61825167],
               [9.13403474, 8.45726439, 3.61821283],
               [9.4616964, 9.5111485, 3.61819543],
               [4.42278787, 10.46021683, 3.61823167],
               [6.79234752, 8.92187581, 3.61822934],
               [5.69927219, 11.08519695, 3.61821084],
               [6.85595009, 10.34200621, 3.61820957],
               [4.35847015, 9.04106319, 3.61825143],
               [5.51719831, 8.29798655, 3.61825024],
               [5.72263337, 12.17643229, 3.61819584],
               [7.83130194, 10.82634955, 3.61819352],
               [3.3826465, 8.55809002, 3.61826749],
               [5.49859882, 7.20740241, 3.61826503],
               [3.32349184, 11.26613504, 3.61823144],
               [7.89250466, 8.11712341, 3.61822951],
               [0.37273091, 14.28285017, 3.61821948],
               [-0.977035, 13.90188469, 3.61823761],
               [-1.74138312, 14.67476446, 3.61823471],
               [0.71010742, 15.70915241, 3.61819708],
               [1.78620427, 15.95469158, 3.61818334],
               [10.8457204, 5.09687687, 3.61824143],
               [12.19578641, 5.47773754, 3.61822328],
               [12.95847236, 4.70308451, 3.61822626],
               [10.50680559, 3.67112699, 3.61826409],
               [9.43022447, 3.42809507, 3.61827782],
               [-0.06047203, 17.96889447, 3.61817397],
               [11.27464967, 1.40875545, 3.61828706],
               [-1.23965905, 18.75973263, 3.61817487],
               [10.01460397, 0.75223787, 3.6183082],
               [1.19939373, 18.62611249, 3.61815277],
               [12.45401394, 0.61881673, 3.61828622],
               [-2.1936356, 18.23114214, 3.61819129],
               [9.10736733, 1.35428574, 3.61830895],
               [2.10650684, 18.02410593, 3.61815203],
               [13.40753623, 1.14850519, 3.6182698],
               [-0.20602077, 16.61385901, 3.6181936],
               [11.41946725, 2.7634077, 3.6182674],
               [-1.34280055, 12.54459736, 3.61825955],
               [-0.33734262, 11.56636889, 3.61826295],
               [-0.62728531, 10.51791086, 3.61827998],
               [-2.74777341, 12.12681738, 3.61827886],
               [-3.49528585, 12.93857514, 3.61827518],
               [12.56093769, 6.83492962, 3.61820136],
               [11.55655167, 7.81538569, 3.618198],
               [11.84601077, 8.86350875, 3.61818098],
               [13.96453831, 7.25123331, 3.61818212],
               [14.713707, 6.44068018, 3.61818571],
               [-4.3269963, 10.33147179, 3.61831844],
               [15.53982146, 9.04754971, 3.61814268],
               [-4.42124265, 8.9150991, 3.61833824],
               [16.73827364, 8.28413998, 3.6181413],
               [-5.52424735, 11.09567254, 3.61831967],
               [15.63558445, 10.46448722, 3.6181226],
               [-3.48617724, 8.35333131, 3.61833679],
               [16.66982618, 7.19748108, 3.61815658],
               [-5.45533958, 12.18244774, 3.61830438],
               [14.70090843, 11.02674282, 3.61812398],
               [-3.08077578, 10.88305503, 3.61829879],
               [14.29409309, 8.49578639, 3.61816219],
               [2.21599647, 10.43941457, 0.0170907],
               [3.38594892, 11.84292724, 0.01706099],
               [4.6042359, 13.12874931, 0.01703197]],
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
                  0.0,
                  0.0,
                  0.0,
                  0.0,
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
