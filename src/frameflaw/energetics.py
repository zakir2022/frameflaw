"""Defect formation energies.

A defect is written as a balanced reaction, for example a missing p-phenylene-
diamine linker in an imine COF::

    pristine + 2 H2O  ->  defect + H2N-C6H4-NH2

and its formation energy is

    E_f = E(defect) + sum E(released) - E(pristine) - sum n_r E(ref_r) - sum n_r dmu_r

The reference molecules (``H2O`` for hydrolysable linkages, ``HCN`` for
triazines) are found automatically from the composition change. ``dmu``
shifts a reference's chemical potential away from its 0 K total energy, e.g.
to model wet versus dry synthesis conditions.

Energies can come from any ASE calculator (ML potentials for screening) or
from finished DFT runs read back by :mod:`frameflaw.bundles`.
"""

from __future__ import annotations

import itertools
from collections import Counter
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field

import numpy as np
from ase import Atoms
from ase.build import molecule

from .defects import Defect

K_B = 8.617333262e-5  # eV/K

#: Reference molecules tried, in order of preference, to balance a defect reaction.
REFERENCES = ("H2O", "HCN", "H2", "NH3", "CO2")


def reference_molecule(name: str, vacuum: float = 6.0) -> Atoms:
    m = molecule(name)
    m.center(vacuum=vacuum)
    m.pbc = True
    return m


def composition(atoms: Atoms | Iterable[Atoms]) -> Counter:
    if isinstance(atoms, Atoms):
        return Counter(atoms.get_chemical_symbols())
    c: Counter = Counter()
    for a in atoms:
        c.update(a.get_chemical_symbols())
    return c


@dataclass
class Reaction:
    """``pristine + sum(references) -> defect + sum(released)``."""

    references: dict[str, int]
    released: list[str]

    def __str__(self) -> str:
        left = ["pristine"] + [f"{n} {r}" if n > 1 else r for r, n in self.references.items() if n]
        right = ["defect"] + list(self.released)
        return " + ".join(left) + " -> " + " + ".join(right)


def balance(pristine: Atoms, defect: Defect, references: Sequence[str] = REFERENCES,
            max_coeff: int = 40) -> Reaction:
    """Find non-negative integer amounts of reference molecules that balance the defect.

    >>> from frameflaw.build import model_cof, supercell
    >>> from frameflaw.defects import Framework
    >>> fw = Framework(supercell(model_cof("imine"), (1, 1, 2)))
    >>> str(balance(fw.atoms, fw.unique(fw.missing_linkers())[0]))
    'pristine + 2 H2O -> defect + C6H8N2'
    """
    delta = composition([defect.atoms, *defect.released])
    delta.subtract(composition(pristine))
    delta = Counter({k: v for k, v in delta.items() if v})
    released = [m.get_chemical_formula() for m in defect.released]
    if not delta:
        return Reaction({}, released)
    refs = {r: composition(molecule(r)) for r in references}
    for size in (1, 2, 3):
        for combo in itertools.combinations(references, size):
            sol = _solve(delta, [refs[r] for r in combo], max_coeff)
            if sol is not None:
                return Reaction(dict(zip(combo, sol)), released)
    raise ValueError(f"Cannot balance composition change {dict(delta)} with {references}")


def _solve(delta: Counter, refs: list[Counter], max_coeff: int) -> list[int] | None:
    elements = sorted(set(delta) | {e for r in refs for e in r})
    if any(e not in {x for r in refs for x in r} for e in delta):
        return None
    A = np.array([[r.get(e, 0) for r in refs] for e in elements], float)
    b = np.array([delta.get(e, 0) for e in elements], float)
    x, *_ = np.linalg.lstsq(A, b, rcond=None)
    xi = np.round(x).astype(int)
    if (xi >= 0).all() and (xi <= max_coeff).all() and np.allclose(A @ xi, b):
        return [int(v) for v in xi]
    return None


@dataclass
class FormationEnergy:
    label: str
    kind: str
    linkage: str
    energy: float
    """Formation energy (eV) of one defect in the cell."""
    bonds_broken: int
    multiplicity: int
    reaction: str
    details: dict = field(default_factory=dict)

    @property
    def per_bond(self) -> float | None:
        return self.energy / self.bonds_broken if self.bonds_broken else None

    def as_dict(self) -> dict:
        return {
            "label": self.label, "kind": self.kind, "linkage": self.linkage,
            "E_f_eV": round(self.energy, 4),
            "E_f_per_bond_eV": None if self.per_bond is None else round(self.per_bond, 4),
            "bonds_broken": self.bonds_broken, "multiplicity": self.multiplicity,
            "reaction": self.reaction, **self.details,
        }


def formation_energy(defect: Defect, reaction: Reaction, e_defect: float, e_pristine: float,
                     e_released: Sequence[float], e_refs: dict[str, float],
                     dmu: dict[str, float] | None = None) -> FormationEnergy:
    """Combine total energies (eV) into a formation energy for ``defect``."""
    dmu = dmu or {}
    e = e_defect + sum(e_released) - e_pristine
    e -= sum(n * (e_refs[r] + dmu.get(r, 0.0)) for r, n in reaction.references.items())
    return FormationEnergy(defect.label, defect.kind, defect.linkage, float(e), defect.n_bonds_broken,
                           defect.multiplicity, str(reaction))


# ---------------------------------------------------------------------- ML workflow


@dataclass
class Relaxed:
    atoms: Atoms
    energy: float
    converged: bool
    steps: int


def relax(atoms: Atoms, calc, fmax: float = 0.05, steps: int = 500, fix: Sequence[int] = (),
          optimizer: str = "FIRE", trajectory: str | None = None, cell: bool = False,
          rattle: float = 0.0, seed: int = 0) -> Relaxed:
    """Relax with any ASE calculator; ``steps=0`` gives a single point.

    ``cell=True`` also relaxes the lattice (use it for the pristine framework
    only; defects are then computed in that fixed cell). ``rattle`` (A) breaks
    the symmetry of idealised starting structures, which otherwise can sit on
    a symmetric saddle point (e.g. linear imine arms).
    """
    from ase.constraints import FixAtoms
    from ase.optimize import BFGS, FIRE, LBFGS

    a = atoms.copy()
    if rattle:
        a.rattle(rattle, seed=seed)
    if fix:
        a.set_constraint(FixAtoms(indices=list(fix)))
    a.calc = calc
    if steps <= 0:
        return Relaxed(_snapshot(a), float(a.get_potential_energy()), True, 0)
    target = a
    if cell:
        from ase.filters import FrechetCellFilter

        target = FrechetCellFilter(a)
    opt = {"FIRE": FIRE, "BFGS": BFGS, "LBFGS": LBFGS}[optimizer](target, logfile=None, trajectory=trajectory)
    conv = bool(opt.run(fmax=fmax, steps=steps))
    return Relaxed(_snapshot(a), float(a.get_potential_energy()), conv, opt.nsteps)


def relax_framework(atoms: Atoms, calc, fmax: float = 0.05, steps: int = 600, optimizer: str = "LBFGS",
                    rattle: float = 0.05, symprec: float = 0.3, seed: int = 0) -> Relaxed:
    """Relax a pristine framework, cell included, without getting stuck on a symmetric saddle.

    1. rattle and relax positions and cell (breaks e.g. linear imine arms);
    2. restore the (possibly lower) space group the structure has found
       (spglib, ``symprec``) and relax again with that symmetry kept.

    The result is a symmetric minimum, so that equivalent defects built on it
    stay equivalent (:class:`frameflaw.Framework` with ``symprec=0.05``).
    """
    from ase.constraints import FixSymmetry
    from ase.spacegroup.symmetrize import refine_symmetry

    r = relax(atoms, calc, fmax, steps, optimizer=optimizer, cell=True, rattle=rattle, seed=seed)
    sym = r.atoms.copy()
    sym.calc = None
    refine_symmetry(sym, symprec=symprec, verbose=False)
    sym.set_constraint(FixSymmetry(sym, symprec=1e-3))
    r2 = relax(sym, calc, fmax, steps, optimizer=optimizer, cell=True)
    out = r2.atoms
    out.info = dict(atoms.info)
    return Relaxed(out, r2.energy, r2.converged, r.steps + r2.steps)


def _snapshot(a: Atoms) -> Atoms:
    """Copy with a single-point calculator, so a shared ML calculator can move on to other cells."""
    from ase.calculators.singlepoint import SinglePointCalculator

    out = a.copy()
    out.set_constraint()
    out.calc = SinglePointCalculator(out, energy=float(a.get_potential_energy()), forces=a.get_forces())
    return out


def get_calculator(name: str = "mace-mp", **kwargs):
    """Short names for common ML potentials (``mace-mp``, ``mace-off``) or ``emt`` for tests.

    Other names (``orb-v3``, ``mattersim``, ``sevennet``, ``uma``, ``mace:<model file>``
    for a fine-tuned model, ...) go to the shared ``reticore.ml`` registry when it is
    installed. Any ASE calculator object can be passed to :func:`compute_formation_energies` instead.
    """
    name = name.lower()
    if name in {"mace", "mace-mp", "mace_mp"}:
        from mace.calculators import mace_mp

        return mace_mp(**({"model": "medium", "dispersion": True, "default_dtype": "float64"} | kwargs))
    if name in {"mace-off", "mace_off"}:
        from mace.calculators import mace_off

        return mace_off(**({"model": "medium", "default_dtype": "float64"} | kwargs))
    if name == "emt":
        from ase.calculators.emt import EMT

        return EMT()
    try:
        from reticore.ml.potentials import get_calculator as shared
    except ImportError:
        raise ValueError(f"Unknown calculator {name!r}; pass an ASE calculator object instead "
                         "(install reticore >= 0.4 for orb-v3, mattersim, sevennet, uma and "
                         "fine-tuned 'mace:<path>' models)") from None
    return shared(name, **kwargs)


def compute_formation_energies(pristine: Atoms, defects: Sequence[Defect], calc, fmax: float = 0.05,
                               steps: int = 500, local_radius: float | None = None,
                               dmu: dict[str, float] | None = None, log=None, optimizer: str = "FIRE",
                               ) -> tuple[list[FormationEnergy], dict]:
    """Relax pristine cell, defect cells, released monomers and references with ``calc``.

    ``local_radius`` (A) freezes every framework atom farther than that from
    the defect centre, which keeps big cells cheap. Molecules are cached by
    formula. Returns the formation energies and the relaxed structures.
    """
    say = log or (lambda *_: None)
    structures: dict[str, Atoms] = {}
    p = relax(pristine, calc, fmax, steps, optimizer=optimizer)
    structures["pristine"] = p.atoms
    say(f"pristine  E = {p.energy:.4f} eV  ({p.steps} steps, converged={p.converged})")
    mol_cache: dict[str, float] = {}

    def mol_energy(m: Atoms, key: str | None = None) -> float:
        f = key or m.get_chemical_formula()
        if f not in mol_cache:
            r = relax(m, calc, fmax, steps, optimizer=optimizer)
            mol_cache[f] = r.energy
            structures[f"molecule/{f}"] = r.atoms
            say(f"molecule {f:12s} E = {r.energy:.4f} eV")
        return mol_cache[f]

    results = []
    for d in defects:
        reaction = balance(pristine, d)
        fix = ()
        if local_radius:
            near = set(d.region(local_radius)) | set(d.added)
            fix = [i for i in range(len(d.atoms)) if i not in near]
        r = relax(d.atoms, calc, fmax, steps, fix=fix, optimizer=optimizer)
        structures[d.label] = r.atoms
        e_rel = [mol_energy(m) for m in d.released]
        e_refs = {name: mol_energy(reference_molecule(name), name) for name in reaction.references}
        fe = formation_energy(d, reaction, r.energy, p.energy, e_rel, e_refs, dmu)
        fe.details = {"converged": r.converged, "steps": r.steps}
        say(f"{d.label:28s} E_f = {fe.energy:8.3f} eV   {reaction}")
        results.append(fe)
    return results, structures


@dataclass
class CommitteeEnergy:
    """Formation energy of one defect from several potentials."""

    label: str
    kind: str
    mean: float
    std: float
    values: dict[str, float]
    flagged: bool
    """True when the potentials disagree by more than the threshold: check with DFT."""

    def as_dict(self) -> dict:
        return {"label": self.label, "kind": self.kind, "E_f_mean_eV": round(self.mean, 4),
                "E_f_std_eV": round(self.std, 4), "flag_for_dft": self.flagged,
                **{f"E_f_{k}_eV": round(v, 4) for k, v in self.values.items()}}


def committee_formation_energies(pristine: Atoms, defects: Sequence[Defect], calcs: dict,
                                 threshold: float = 0.15, log=None, **kwargs,
                                 ) -> tuple[list[CommitteeEnergy], dict[str, list[FormationEnergy]]]:
    """Run :func:`compute_formation_energies` with every potential in ``calcs``.

    ``calcs`` maps a name to an ASE calculator (or to a name for
    :func:`get_calculator`). The spread between potentials is a cheap,
    model-free uncertainty: a defect whose standard deviation exceeds
    ``threshold`` (eV) is flagged for a DFT check. Returns the committee
    summary per defect and the full results of each potential.
    """
    if len(calcs) < 2:
        raise ValueError("a committee needs at least two potentials")
    say = log or (lambda *_: None)
    per_model: dict[str, list[FormationEnergy]] = {}
    for name, calc in calcs.items():
        say(f"--- {name}")
        if isinstance(calc, str):
            calc = get_calculator(calc)
        per_model[name], _ = compute_formation_energies(pristine, defects, calc, log=log, **kwargs)
    out = []
    for i, d in enumerate(defects):
        values = {n: res[i].energy for n, res in per_model.items()}
        v = np.array(list(values.values()))
        std = float(v.std(ddof=1))
        out.append(CommitteeEnergy(d.label, per_model[next(iter(per_model))][i].kind, float(v.mean()),
                                   std, values, std > threshold))
        say(f"{d.label:28s} E_f = {v.mean():8.3f} +- {std:.3f} eV" + ("  <- check with DFT" if std > threshold else ""))
    return out, per_model


def equilibrium_fraction(energies: Sequence[float], multiplicities: Sequence[int],
                         temperature: float = 393.15) -> np.ndarray:
    """Boltzmann populations of competing defects (and the pristine state, energy 0).

    Returns ``[p_pristine, p_1, ..., p_n]``. A qualitative crystallinity
    indicator: linkages whose defects carry a large weight at synthesis
    temperature are expected to give less ordered materials.
    """
    e = np.concatenate([[0.0], np.asarray(energies, float)])
    g = np.concatenate([[1.0], np.asarray(multiplicities, float)])
    w = g * np.exp(-(e - e.min()) / (K_B * temperature))
    return w / w.sum()
