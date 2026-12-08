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
             'O',
             'C',
             'H',
             'C',
             'C',
             'O',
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
             'H',
             'H',
             'C',
             'C',
             'O',
             'C',
             'H',
             'C',
             'C',
             'O',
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
             'H',
             'H',
             'C',
             'C',
             'O',
             'C',
             'H',
             'C',
             'C',
             'O',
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
             'H',
             'H',
             'C',
             'C',
             'O',
             'C',
             'H',
             'C',
             'C',
             'O',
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
             'H',
             'H',
             'C',
             'C',
             'O',
             'C',
             'H',
             'C',
             'C',
             'O',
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
             'H',
             'H',
             'C',
             'C',
             'O',
             'C',
             'H',
             'C',
             'C',
             'O',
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
             'H',
             'H'],
 'element_names': ['Carbon',
                   'Carbon',
                   'Oxygen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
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
                   'Hydrogen',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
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
                   'Hydrogen',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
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
                   'Hydrogen',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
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
                   'Hydrogen',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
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
                   'Hydrogen',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
                   'Carbon',
                   'Hydrogen',
                   'Carbon',
                   'Carbon',
                   'Oxygen',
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
                   'Hydrogen',
                   'Hydrogen'],
 'positions': [[1.07785808, 11.95213805, -0.0158892],
               [1.43240768, 13.37250836, -0.01598207],
               [2.62168605, 13.7827842, -0.0159552],
               [2.0706906, 10.98197682, -0.01576475],
               [1.81162556, 9.92789682, -0.01569563],
               [10.15795887, 7.45430372, -0.01509104],
               [9.80340927, 6.03393342, -0.01499817],
               [8.6141309, 5.62365757, -0.01502504],
               [9.16512635, 8.42446495, -0.01521549],
               [9.42419139, 9.47854495, -0.01528461],
               [4.47742733, 10.49965793, -0.01560836],
               [6.75838962, 8.90678384, -0.01537188],
               [5.75108802, 11.0964159, -0.01559181],
               [6.88911051, 10.30724422, -0.01547426],
               [4.34670644, 9.09919755, -0.01550598],
               [5.48472893, 8.31002587, -0.01538843],
               [5.82241608, 12.18576151, -0.01567295],
               [7.87607116, 10.7630325, -0.01546092],
               [3.35974579, 8.64340927, -0.01551932],
               [5.41340087, 7.22068026, -0.01530729],
               [3.37064361, 11.32049246, -0.01572683],
               [7.86517334, 8.08594931, -0.01525341],
               [3.51769687, 12.34367395, -0.01579909],
               [7.71812008, 7.06276783, -0.01518115],
               [0.34077253, 14.34763144, -0.01611178],
               [-1.06657904, 13.94449524, -0.01614998],
               [-2.01652753, 14.7693026, -0.01626102],
               [0.68454055, 15.69253023, -0.01619932],
               [1.72693312, 15.99521334, -0.01617134],
               [10.89504442, 5.05881034, -0.01486846],
               [12.30239599, 5.46194653, -0.01483026],
               [13.25234448, 4.63713918, -0.01471922],
               [10.5512764, 3.71391154, -0.01478092],
               [9.50888383, 3.41122844, -0.0148089],
               [-0.1011274, 18.01798483, -0.01641886],
               [11.33694435, 1.38845694, -0.01456138],
               [-1.25476531, 18.82262835, -0.01653839],
               [10.05874963, 0.80143436, -0.01457891],
               [1.17706732, 18.60500741, -0.01640133],
               [12.49058226, 0.58381342, -0.01444185],
               [-2.2338303, 18.33972745, -0.01654923],
               [9.17054509, 1.42827321, -0.0146715],
               [2.06527186, 17.97816856, -0.01630874],
               [13.46964725, 1.06671432, -0.01443101],
               [-0.2585991, 16.64906475, -0.01632025],
               [11.49441605, 2.75737703, -0.01465999],
               [-1.21822689, 16.26482586, -0.0163378],
               [12.45404384, 3.14161591, -0.01464244],
               [-1.36524283, 12.51154992, -0.01605338],
               [-0.31244086, 11.49431581, -0.01592231],
               [-0.55177075, 10.25923261, -0.01583814],
               [-2.70184336, 12.13681236, -0.01609029],
               [-3.4851709, 12.88820925, -0.01618738],
               [12.60105978, 6.89489185, -0.01492686],
               [11.54825781, 7.91212596, -0.01505793],
               [11.7875877, 9.14720916, -0.0151421],
               [13.93766031, 7.26962942, -0.01488995],
               [14.72098785, 6.51823252, -0.01479286],
               [-4.32291215, 10.29367665, -0.01602713],
               [15.5587291, 9.11276512, -0.0149531],
               [-4.44293493, 8.89227516, -0.01592415],
               [16.70620292, 8.29932732, -0.0148332],
               [-5.47038597, 11.10711445, -0.01614704],
               [15.67875188, 10.51416662, -0.01505609],
               [-3.53519799, 8.28583045, -0.01583218],
               [16.60744682, 7.21670019, -0.01475394],
               [-5.37162987, 12.18974158, -0.0162263],
               [14.77101494, 11.12061133, -0.01514806],
               [-3.05865673, 10.8417622, -0.01600727],
               [14.29447368, 8.56467957, -0.01497297],
               [-2.2460822, 10.20281961, -0.01591747],
               [13.48189915, 9.20362217, -0.01506277],
               [1.07768529, 11.95240987, 3.48163886],
               [1.43223489, 13.37278017, 3.48154599],
               [2.62151326, 13.78305602, 3.48157286],
               [2.0705178, 10.98224864, 3.48176331],
               [1.81145277, 9.92816864, 3.48183243],
               [10.15778607, 7.45457554, 3.48243702],
               [9.80323647, 6.03420523, 3.48252989],
               [8.6139581, 5.62392939, 3.48250301],
               [9.16495356, 8.42473677, 3.48231257],
               [9.42401859, 9.47881676, 3.48224345],
               [4.47725454, 10.49992974, 3.48191969],
               [6.75821682, 8.90705566, 3.48215618],
               [5.75091523, 11.09668772, 3.48193624],
               [6.88893772, 10.30751604, 3.4820538],
               [4.34653364, 9.09946937, 3.48202208],
               [5.48455613, 8.31029769, 3.48213963],
               [5.82224328, 12.18603333, 3.48185511],
               [7.87589836, 10.76330432, 3.48206714],
               [3.359573, 8.64368109, 3.48200874],
               [5.41322808, 7.22095208, 3.48222077],
               [3.37047082, 11.32076428, 3.48180122],
               [7.86500054, 8.08622112, 3.48227465],
               [3.51752408, 12.34394576, 3.48172897],
               [7.71794728, 7.06303964, 3.4823469],
               [0.34059973, 14.34790325, 3.48141627],
               [-1.06675184, 13.94476706, 3.48137807],
               [-2.01670032, 14.76957441, 3.48126704],
               [0.68436775, 15.69280205, 3.48132874],
               [1.72676032, 15.99548515, 3.48135671],
               [10.89487163, 5.05908215, 3.4826596],
               [12.30222319, 5.46221835, 3.4826978],
               [13.25217168, 4.63741099, 3.48280883],
               [10.55110361, 3.71418335, 3.48274714],
               [9.50871104, 3.41150025, 3.48271916],
               [-0.1013002, 18.01825665, 3.48110919],
               [11.33677155, 1.38872876, 3.48296668],
               [-1.2549381, 18.82290017, 3.48098967],
               [10.05857684, 0.80170618, 3.48294915],
               [1.17689452, 18.60527922, 3.48112672],
               [12.49040946, 0.58408523, 3.48308621],
               [-2.2340031, 18.33999927, 3.48097882],
               [9.17037229, 1.42854503, 3.48285655],
               [2.06509907, 17.97844037, 3.48121932],
               [13.46947446, 1.06698613, 3.48309705],
               [-0.2587719, 16.64933656, 3.4812078],
               [11.49424326, 2.75764884, 3.48286807],
               [-1.21839969, 16.26509767, 3.48119025],
               [12.45387105, 3.14188773, 3.48288562],
               [-1.36541562, 12.51182174, 3.48147468],
               [-0.31261366, 11.49458763, 3.48160575],
               [-0.55194354, 10.25950443, 3.48168991],
               [-2.70201616, 12.13708417, 3.48143777],
               [-3.4853437, 12.88848107, 3.48134067],
               [12.60088698, 6.89516367, 3.48260119],
               [11.54808502, 7.91239777, 3.48247012],
               [11.7874149, 9.14748097, 3.48238596],
               [13.93748751, 7.26990123, 3.4826381],
               [14.72081506, 6.51850434, 3.4827352],
               [-4.32308495, 10.29394847, 3.48150092],
               [15.55855631, 9.11303694, 3.48257495],
               [-4.44310773, 8.89254697, 3.4816039],
               [16.70603012, 8.29959914, 3.48269486],
               [-5.47055877, 11.10738627, 3.48138101],
               [15.67857909, 10.51443843, 3.48247197],
               [-3.53537079, 8.28610226, 3.48169588],
               [16.60727403, 7.21697201, 3.48277412],
               [-5.37180267, 12.1900134, 3.48130175],
               [14.77084215, 11.12088314, 3.48237999],
               [-3.05882952, 10.84203402, 3.48152079],
               [14.29430088, 8.56495139, 3.48255509],
               [-2.246255, 10.20309142, 3.48161059],
               [13.48172635, 9.20389398, 3.48246528]],
 'cell': [[22.40159183, -0.00197729, 0.00110691],
          [-11.19908346, 19.40133622, -0.00206109],
          [-0.00034559, 0.00054363, 6.99505611]],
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
