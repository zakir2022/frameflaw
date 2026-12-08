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
             'O',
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
                   'Oxygen',
                   'Hydrogen',
                   'Cobalt',
                   'Oxygen',
                   'Carbon',
                   'Carbon',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen',
                   'Hydrogen'],
 'positions': [[1.10555965, 11.95842148, 6.97916798],
               [1.47011666, 13.39849611, 6.97907382],
               [2.6448483, 13.77227182, 6.97910312],
               [2.06842464, 10.96884408, 6.97929227],
               [1.77304273, 9.92116884, 6.97935922],
               [10.12956363, 7.44911071, 6.97996401],
               [9.76503222, 6.00903996, 6.98005803],
               [8.59025549, 5.63525041, 6.98002914],
               [9.16670542, 8.43868199, 6.97983958],
               [9.46208294, 9.48636079, 6.97977291],
               [0.35233741, 14.35461417, 6.97894448],
               [-1.04901641, 13.93767547, 6.97890752],
               [-2.00070187, 14.76016922, 6.9787965],
               [0.67851714, 15.7033949, 6.97885579],
               [1.71997857, 16.01435715, 6.97888299],
               [10.88278773, 5.05291348, 6.98018761],
               [12.28413879, 5.46985536, 6.98022431],
               [13.23583027, 4.64735787, 6.98033546],
               [10.55660863, 3.70413677, 6.98027629],
               [9.51514683, 3.39317199, 6.98024891],
               [-0.1129763, 18.02207229, 6.97863653],
               [11.34810289, 1.38545748, 6.9804956],
               [-1.2616034, 18.83437156, 6.97851657],
               [10.0649332, 0.81136145, 6.98047665],
               [1.17019199, 18.59616779, 6.97865513],
               [12.49672847, 0.57315698, 6.98061543],
               [-2.24662323, 18.3665933, 6.97850427],
               [9.18411647, 1.44958229, 6.98038375],
               [2.05100935, 17.95794629, 6.97874832],
               [13.48174956, 1.04093653, 6.9806278],
               [-0.2719513, 16.65414267, 6.97873481],
               [11.50707817, 2.75338376, 6.98039703],
               [-1.23262369, 16.27547542, 6.97871684],
               [12.46774904, 3.13205431, 6.98041514],
               [-1.34293073, 12.50225171, 6.97900457],
               [-0.28608653, 11.49256647, 6.97913535],
               [-0.52633292, 10.2606304, 6.97921911],
               [-2.68269843, 12.12678358, 6.97896768],
               [-3.46501109, 12.88169951, 6.97887031],
               [12.57805669, 6.90527754, 6.98012743],
               [11.5212111, 7.91495678, 6.97999669],
               [11.76145964, 9.14690347, 6.97991261],
               [13.9178236, 7.28074507, 6.98016438],
               [14.70013693, 6.52582926, 6.98026168],
               [-4.31614015, 10.28694138, 6.97902993],
               [15.5512662, 9.12058908, 6.98010218],
               [-4.45071377, 8.88568166, 6.97913204],
               [16.69327922, 8.30077899, 6.98022231],
               [-5.45815473, 11.10674908, 6.9789097],
               [15.6858418, 10.52184586, 6.97999983],
               [-3.55144732, 8.26874479, 6.97922452],
               [16.58425361, 7.2181023, 6.98030099],
               [-5.34912851, 12.18942645, 6.97883101],
               [14.78657287, 11.13878509, 6.97990746],
               [-3.04799176, 10.8317127, 6.97905029],
               [14.28311668, 8.57581782, 6.98008173],
               [-2.24651002, 10.18410842, 6.97914013],
               [13.48163581, 9.22342009, 6.9799919],
               [1.07254977, 11.95895309, 3.4816381],
               [1.42899023, 13.37911841, 3.48154531],
               [2.61399557, 13.79295591, 3.48157175],
               [2.06707328, 10.98840129, 3.48176266],
               [1.80349189, 9.93290668, 3.48183165],
               [10.16292096, 7.44803275, 3.4824378],
               [9.80648821, 6.02786904, 3.48253055],
               [8.62147021, 5.6140273, 3.48250437],
               [9.16839906, 8.41858351, 3.48231325],
               [9.43197917, 9.47407907, 3.48224419],
               [4.47547832, 10.50425518, 3.48191924],
               [6.75999285, 8.90273102, 3.48215648],
               [5.7544717, 11.10028208, 3.4819361],
               [6.8938033, 10.30512593, 3.48205424],
               [4.34166704, 9.1018595, 3.48202168],
               [5.48100097, 8.30670256, 3.48213979],
               [5.83320046, 12.18761611, 3.48185554],
               [7.88677568, 10.74975111, 3.48206874],
               [3.3486959, 8.65723444, 3.48200712],
               [5.40227095, 7.2193699, 3.48222035],
               [3.36800159, 11.32495546, 3.48180078],
               [7.8674692, 8.08202806, 3.48227518],
               [3.53267889, 12.34187218, 3.48172984],
               [7.70279274, 7.06511433, 3.48234602],
               [0.33565466, 14.35270282, 3.48141566],
               [-1.07285668, 13.95225613, 3.48137717],
               [-2.02106122, 14.77856954, 3.48126608],
               [0.68198047, 15.69685948, 3.48132828],
               [1.72494216, 16.00134251, 3.48135617],
               [10.89981611, 5.05428216, 3.48266021],
               [12.30832681, 5.45473003, 3.48269863],
               [13.25653369, 4.62841545, 3.48280981],
               [10.55349132, 3.71012748, 3.48274765],
               [9.5105291, 3.40564295, 3.48271966],
               [-0.10762625, 18.0206649, 3.48110866],
               [11.34309788, 1.38632009, 3.48296727],
               [-1.25906253, 18.82994878, 3.4809889],
               [10.06186757, 0.8077085, 3.48294889],
               [1.17360361, 18.59927901, 3.4811271],
               [12.49453312, 0.57703624, 3.48308696],
               [-2.2422159, 18.35789439, 3.480977],
               [9.17860196, 1.44295147, 3.48285583],
               [2.05687009, 17.96403329, 3.48122001],
               [13.47768724, 1.04909078, 3.48309887],
               [-0.26307065, 16.6523679, 3.48120739],
               [11.49854141, 2.75461679, 3.4828685],
               [-1.2229046, 16.27021307, 3.48118964],
               [12.45837617, 3.13677237, 3.48288628],
               [-1.37173702, 12.51945755, 3.48147368],
               [-0.31760909, 11.50355849, 3.4816048],
               [-0.55877732, 10.26836408, 3.48168888],
               [-2.70737986, 12.14051598, 3.48143722],
               [-3.49464207, 12.88916899, 3.48134015],
               [12.60720883, 6.88752782, 3.48260199],
               [11.55307968, 7.90342582, 3.48247103],
               [11.79424883, 9.13862187, 3.48238686],
               [13.94285209, 7.26646928, 3.48263859],
               [14.73011313, 6.51781684, 3.4827357],
               [-4.32166621, 10.28945976, 3.48150128],
               [15.5571377, 9.11752671, 3.48257457],
               [-4.44632626, 8.88713826, 3.48160408],
               [16.70041506, 8.29965782, 3.48269464],
               [-5.46494457, 11.10732702, 3.48138135],
               [15.68179837, 10.51984634, 3.4824717],
               [-3.54658678, 8.27080649, 3.48169655],
               [16.59238248, 7.2169993, 3.48277336],
               [-5.35691048, 12.18998657, 3.48130243],
               [14.78205734, 11.1361791, 3.48237939],
               [-3.05998294, 10.84280577, 3.48152067],
               [14.29545423, 8.56417908, 3.48255522],
               [-2.24955665, 10.20275848, 3.48161048],
               [13.48502827, 9.20422687, 3.48246545],
               [3.36158714, 11.2570486, 6.97933389],
               [7.87353565, 8.15048201, 6.97979828],
               [7.34864437, 8.97468206, 6.97970807],
               [4.45855201, 12.92937275, 6.9792582],
               [6.33389674, 13.46377161, 6.97930936],
               [7.57164997, 13.60846114, 6.2772895],
               [7.46196302, 13.9932468, 7.68139376],
               [7.79576177, 14.46409197, 5.5924028],
               [8.28069712, 12.7622793, 6.09665608],
               [7.61845958, 15.08607426, 7.86205078],
               [8.10339493, 13.3842616, 8.36630406]],
 'cell': [[22.40159183, -0.00197729, 0.00110691],
          [-11.19908346, 19.40133622, -0.00206109],
          [-0.00034559, 0.00054363, 6.99505611]],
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
 'charge': 1,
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
