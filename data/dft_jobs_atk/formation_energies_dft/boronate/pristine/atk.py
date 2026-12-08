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
             'O'],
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
                   'Oxygen'],
 'positions': [[1.21737861, 11.61210142, -0.00393451],
               [1.21815298, 13.00430845, -0.00392018],
               [2.15717246, 13.54658159, -0.00393329],
               [2.53085888, 10.85394503, -0.00396848],
               [9.45635301, 6.85646766, -0.00414762],
               [9.45557864, 5.46426064, -0.00416195],
               [8.51655916, 4.9219875, -0.00414883],
               [8.14287274, 7.61462406, -0.00411365],
               [4.68595768, 10.43303415, -0.00401575],
               [3.97327156, 9.19832961, -0.00401427],
               [6.70046006, 9.27023948, -0.00406786],
               [5.98777395, 8.03553493, -0.00406638],
               [6.06784841, 10.50068714, -0.00404258],
               [4.60588321, 7.96788195, -0.00403955],
               [6.61192534, 11.44328198, -0.0040437],
               [4.06180629, 7.02528711, -0.00403843],
               [3.80623482, 11.47381073, -0.0039875],
               [2.63202108, 9.43952519, -0.00398507],
               [8.04171055, 9.0290439, -0.00409706],
               [6.8674968, 6.99475836, -0.00409463],
               [0.01193478, 13.69949092, -0.00388899],
               [-1.19413906, 13.00405803, -0.00387213],
               [-2.13327111, 13.54613619, -0.00384783],
               [0.01177734, 15.2160764, -0.00387336],
               [10.66179684, 4.76907817, -0.00419314],
               [11.86787068, 5.46451106, -0.00421],
               [12.80700273, 4.9224329, -0.0042343],
               [10.66195428, 3.25249269, -0.00420877],
               [-0.70125254, 17.29290214, -0.00383776],
               [0.72437602, 17.29305013, -0.00386615],
               [9.94935561, 1.17551895, -0.00421598],
               [11.37498417, 1.17566695, -0.00424437],
               [9.2000625, 0.01243737, -0.00421303],
               [12.12451873, 0.01274096, -0.00427129],
               [8.11171296, 0.01232438, -0.00419136],
               [13.21286828, 0.01285394, -0.00429296],
               [-1.16273007, 16.01065151, -0.00384177],
               [1.18611976, 16.01089535, -0.00388856],
               [9.48761186, 2.45767374, -0.00419357],
               [11.83646169, 2.45791758, -0.00424035],
               [-1.19307563, 11.61185119, -0.00388649],
               [0.01222383, 10.91507705, -0.00391768],
               [0.0123364, 9.83072576, -0.00392886],
               [-2.50639847, 10.8534221, -0.00386815],
               [11.86680726, 6.8567179, -0.00419564],
               [10.66150779, 7.55349203, -0.00416445],
               [10.66139522, 8.63784333, -0.00415327],
               [13.18013009, 7.61514698, -0.00421398],
               [-3.94846737, 9.19750724, -0.00385648],
               [-4.66140982, 10.43206379, -0.00382956],
               [15.33514145, 8.0365053, -0.00425257],
               [14.622199, 9.27106185, -0.00422565],
               [-4.58082354, 7.96692827, -0.00385656],
               [-6.04331457, 10.49942986, -0.00380134],
               [-4.03655092, 7.0244464, -0.00387712],
               [-6.58758719, 11.44191172, -0.00378078],
               [-2.60726699, 9.43898129, -0.00388071],
               [-3.78190308, 11.47302299, -0.00383635],
               [14.4556347, 6.99554609, -0.00424578],
               [13.28099862, 9.0295878, -0.00420142],
               [1.21744661, 11.61206625, 3.40988566],
               [1.21822098, 13.00427328, 3.40989999],
               [2.15724047, 13.54654641, 3.40988687],
               [2.53092689, 10.85390985, 3.40985169],
               [9.45642102, 6.85643249, 3.40967255],
               [9.45564665, 5.46422546, 3.40965822],
               [8.51662716, 4.92195233, 3.40967134],
               [8.14294074, 7.61458889, 3.40970652],
               [4.68602568, 10.43299898, 3.40980442],
               [3.97333957, 9.19829443, 3.4098059],
               [6.70052806, 9.27020431, 3.40975231],
               [5.98784195, 8.03549976, 3.40975379],
               [6.06791641, 10.50065196, 3.40977759],
               [4.60595122, 7.96784678, 3.40978062],
               [6.61199334, 11.44324681, 3.40977647],
               [4.06187429, 7.02525193, 3.40978174],
               [3.80630283, 11.47377556, 3.40983267],
               [2.63208908, 9.43949002, 3.4098351],
               [8.04177855, 9.02900873, 3.40972311],
               [6.8675648, 6.99472319, 3.40972554],
               [0.01200278, 13.69945574, 3.40993118],
               [-1.19407105, 13.00402285, 3.40994804],
               [-2.13320311, 13.54610101, 3.40997234],
               [0.01184535, 15.21604123, 3.40994681],
               [10.66186484, 4.769043, 3.40962703],
               [11.86793868, 5.46447589, 3.40961017],
               [12.80707073, 4.92239773, 3.40958587],
               [10.66202228, 3.25245751, 3.4096114],
               [-0.70118454, 17.29286697, 3.40998241],
               [0.72444402, 17.29301496, 3.40995402],
               [9.94942361, 1.17548378, 3.40960419],
               [11.37505217, 1.17563178, 3.4095758],
               [9.20013051, 0.01240219, 3.40960714],
               [12.12458674, 0.01270579, 3.40954888],
               [8.11178096, 0.01228921, 3.40962881],
               [13.21293628, 0.01281877, 3.4095272],
               [-1.16266207, 16.01061634, 3.40997839],
               [1.18618776, 16.01086018, 3.40993161],
               [9.48767987, 2.45763857, 3.4096266],
               [11.8365297, 2.4578824, 3.40957981],
               [-1.19300763, 11.61181602, 3.40993368],
               [0.01229184, 10.91504188, 3.40990249],
               [0.01240441, 9.83069058, 3.40989131],
               [-2.50633047, 10.85338693, 3.40995202],
               [11.86687526, 6.85668272, 3.40962453],
               [10.66157579, 7.55345686, 3.40965572],
               [10.66146322, 8.63780816, 3.4096669],
               [13.18019809, 7.61511181, 3.40960619],
               [-3.94839937, 9.19747207, 3.40996369],
               [-4.66134182, 10.43202862, 3.40999061],
               [15.33520945, 8.03647012, 3.4095676],
               [14.622267, 9.27102668, 3.40959452],
               [-4.58075554, 7.96689309, 3.40996361],
               [-6.04324657, 10.49939468, 3.41001883],
               [-4.03648292, 7.02441123, 3.40994305],
               [-6.58751919, 11.44187655, 3.41003939],
               [-2.60719899, 9.43894612, 3.40993946],
               [-3.78183507, 11.47298782, 3.40998382],
               [14.4557027, 6.99551092, 3.40957439],
               [13.28106662, 9.02955262, 3.40961875]],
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
