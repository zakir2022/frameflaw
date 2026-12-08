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
             'H',
             'O',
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
                   'Hydrogen',
                   'Oxygen',
                   'Hydrogen',
                   'Hydrogen'],
 'positions': [[0.42185599, 11.37030016, 6.97874917],
               [0.96934866, 12.74973016, 6.97894576],
               [2.20067033, 12.95951169, 6.97885382],
               [1.11676566, 10.15941689, 6.97825351],
               [0.57997033, 9.2171083, 6.97562856],
               [9.83026373, 7.08253097, 6.98002147],
               [9.37984708, 5.67075053, 6.98008875],
               [8.16702208, 5.40345985, 6.98004051],
               [9.03890512, 8.22751291, 6.97999354],
               [9.58854713, 9.15408183, 6.98007094],
               [5.8454777, 12.16944934, 6.97913431],
               [7.09681074, 9.63085956, 6.9795887],
               [7.25351517, 12.06862675, 6.97946407],
               [7.86098215, 10.81996901, 6.97961272],
               [5.10086237, 10.96849438, 6.97872913],
               [5.69421118, 9.72439406, 6.97928289],
               [7.85268857, 12.97938823, 6.97956678],
               [8.94895881, 10.79743878, 6.97975656],
               [4.02817934, 11.08389506, 6.97818324],
               [5.10267991, 8.80856325, 6.97938444],
               [5.1867465, 13.34833983, 6.97917455],
               [7.70753723, 8.37692805, 6.9797924],
               [5.69298238, 14.22191526, 6.97932732],
               [7.156758, 7.51937827, 6.97979438],
               [-0.00249101, 13.85085895, 6.9790442],
               [-1.45483476, 13.60163422, 6.97900136],
               [-2.33116579, 14.50911634, 6.97881185],
               [0.44542061, 15.17707028, 6.97893641],
               [1.50642182, 15.41744957, 6.9789486],
               [10.4424553, 4.63786803, 6.98020607],
               [11.86524946, 4.99414842, 6.98022674],
               [12.80872021, 4.15632877, 6.98035218],
               [10.09948231, 3.28609104, 6.9802944],
               [9.05768299, 2.97310865, 6.98027101],
               [-0.32828802, 17.56125441, 6.97866785],
               [10.97140235, 0.95299655, 6.98051096],
               [-1.51740791, 18.32205063, 6.97854399],
               [9.72531132, 0.30509082, 6.98049936],
               [0.91975838, 18.20495151, 6.9786759],
               [12.16219288, 0.19062654, 6.98062863],
               [-2.47457219, 17.79850452, 6.97853716],
               [8.81374409, 0.8998417, 6.9804069],
               [1.82651017, 17.59953665, 6.97876732],
               [13.1215007, 0.71039025, 6.98063416],
               [-0.44451254, 16.18711593, 6.97878285],
               [11.05593283, 2.33108938, 6.98041057],
               [-1.42120311, 15.8251907, 6.97874429],
               [12.0115111, 2.73377126, 6.98042567],
               [-1.93049412, 12.22736406, 6.97917247],
               [-1.00919185, 11.11550913, 6.97931715],
               [-1.38872121, 9.90118027, 6.97966104],
               [-3.30478802, 11.98403583, 6.97899959],
               [-4.04091519, 12.78325863, 6.97901273],
               [12.22390345, 6.40632843, 6.98008892],
               [11.22199379, 7.39979897, 6.97997353],
               [11.52856025, 8.69450686, 6.97983021],
               [13.58034698, 6.80442652, 6.98010001],
               [14.35780315, 6.03973032, 6.98024784],
               [-4.93617935, 10.09922204, 6.97891953],
               [15.06892465, 8.72997527, 6.98006164],
               [-4.93657954, 8.68692322, 6.97914257],
               [16.27518059, 7.99828412, 6.98024602],
               [-6.12947516, 10.83895479, 6.978901],
               [15.07580243, 10.14811267, 6.97999884],
               [-3.98518161, 8.15402542, 6.97932378],
               [16.23647428, 6.9102088, 6.98035835],
               [-6.07588566, 11.92824691, 6.97885596],
               [14.11577972, 10.66853816, 6.97992695],
               [-3.71413775, 10.71019058, 6.97863465],
               [13.8709517, 8.08868623, 6.97991102],
               [-2.89504312, 10.04943559, 6.97866109],
               [12.58956784, 8.75411148, 6.97981029],
               [1.16793974, 12.02645447, 3.48168451],
               [1.52076687, 13.44851163, 3.48153775],
               [2.71127778, 13.86290618, 3.48152617],
               [2.16025175, 11.05604, 3.48182758],
               [1.90277887, 10.00032409, 3.4818599],
               [10.24391766, 7.52331824, 3.48244823],
               [9.89620518, 6.10074051, 3.48252909],
               [8.70991647, 5.68603003, 3.48248561],
               [9.2470047, 8.48875019, 3.48231441],
               [9.50030438, 9.54411896, 3.48224738],
               [4.56750322, 10.57422815, 3.48185457],
               [6.83960297, 8.96768633, 3.4821296],
               [5.84705065, 11.16427578, 3.48184051],
               [6.9781612, 10.36781526, 3.48200833],
               [4.42891642, 9.17539279, 3.48196156],
               [5.56284848, 8.37692774, 3.48210992],
               [5.9343882, 12.25196261, 3.48176806],
               [7.96913743, 10.8172587, 3.4820414],
               [3.43620722, 8.73032602, 3.48196585],
               [5.48192586, 7.28908992, 3.48221665],
               [3.46184117, 11.39686661, 3.48174668],
               [7.94617505, 8.14453202, 3.48226485],
               [3.6122208, 12.41710555, 3.48169866],
               [7.7938185, 7.12431198, 3.48233654],
               [0.42892349, 14.41978002, 3.48142761],
               [-0.97755231, 14.01498263, 3.48139577],
               [-1.92869266, 14.83904473, 3.48127852],
               [0.76861758, 15.76573585, 3.48133111],
               [1.80978217, 16.07414367, 3.4813523],
               [10.98794671, 5.12855788, 3.48266769],
               [12.39391247, 5.53877116, 3.48271729],
               [13.34529418, 4.716712, 3.48282548],
               [10.64600056, 3.78284462, 3.4827507],
               [9.60294795, 3.479007, 3.48271974],
               [-0.02175242, 18.08832683, 3.48110729],
               [11.43047811, 1.45656576, 3.48296612],
               [-1.17179843, 18.89987374, 3.48098717],
               [10.14931805, 0.87768893, 3.48294746],
               [1.25913362, 18.66814093, 3.48112581],
               [12.580721, 0.64657923, 3.4830857],
               [-2.15568835, 18.43003576, 3.480975],
               [9.2652545, 1.51211299, 3.4828546],
               [2.14209807, 18.03331874, 3.48121866],
               [13.56264837, 1.1209044, 3.48309751],
               [-0.17911164, 16.71942165, 3.48120654],
               [11.5888641, 2.82544211, 3.48286879],
               [-1.13844415, 16.33803744, 3.48118922],
               [12.54996201, 3.20095776, 3.48288803],
               [-1.27606795, 12.58219198, 3.48150329],
               [-0.22078605, 11.56947627, 3.48165469],
               [-0.46170608, 10.33281889, 3.48177259],
               [-2.61258248, 12.20458264, 3.48146935],
               [-3.39681909, 12.95520234, 3.48139386],
               [12.6869651, 6.97116644, 3.48263722],
               [11.63046974, 7.98302707, 3.48250354],
               [11.86778335, 9.22047124, 3.48243853],
               [14.02274748, 7.34725548, 3.48269136],
               [14.80889259, 6.59775953, 3.4828126],
               [-4.2341629, 10.35827232, 3.48149212],
               [15.64344051, 9.18922359, 3.48258681],
               [-4.3588206, 8.95655614, 3.48159878],
               [16.78662577, 8.37066849, 3.48270275],
               [-5.37585204, 11.17837625, 3.48137826],
               [15.77063325, 10.59169517, 3.48247749],
               [-3.4569067, 8.34260718, 3.48169816],
               [16.67907334, 7.28825988, 3.48278966],
               [-5.26754676, 12.26100018, 3.48131116],
               [14.8697186, 11.20606241, 3.48239166],
               [-2.97034768, 10.90882051, 3.48150775],
               [14.37939463, 8.64222192, 3.48258833],
               [-2.16154902, 10.26767708, 3.48155909],
               [13.57268718, 9.28440402, 3.48250134],
               [2.42673823, 10.05620153, 6.98532894],
               [2.7108656, 9.11895563, 6.98107034],
               [4.16413513, 13.37454273, 6.97912931]],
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
