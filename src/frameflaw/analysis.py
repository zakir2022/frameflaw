"""Observables for comparing defective models with experiment: PXRD patterns and pore sizes.

* :func:`powder_pattern` simulates a Cu K-alpha powder pattern from the
  periodic structure (kinematic structure factors, Waasmaier-Kirfel form
  factors, Lorentz-polarisation, Gaussian broadening). Missing linkers and
  hydrolysis lower and broaden the low-angle (100) peak, which is what is
  usually reported for poorly crystalline COFs.
* :func:`pore_metrics` gives the largest cavity diameter, the geometric
  void fraction and the probe-accessible volume on a grid, enough to compare
  with BET-derived pore widths of defective samples.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from ase import Atoms
from ase.data import atomic_numbers
from ase.data.vdw import vdw_radii

# Cromer-Mann coefficients (a1..a4, b1..b4, c) for light elements missing from ASE's table.
_CROMER_MANN = {
    "H": ((0.489918, 0.262003, 0.196767, 0.049879), (20.6593, 7.74039, 49.5519, 2.20159), 0.001305),
    "B": ((2.0545, 1.3326, 1.0979, 0.7068), (23.2185, 1.0210, 60.3498, 0.1403), -0.1932),
}


def form_factor(symbol: str, s_half: np.ndarray) -> np.ndarray:
    """Atomic X-ray form factor at ``sin(theta)/lambda = s_half`` (1/A)."""
    s2 = np.asarray(s_half, float) ** 2
    if symbol in _CROMER_MANN:
        a, b, c = _CROMER_MANN[symbol]
        return c + sum(ai * np.exp(-bi * s2) for ai, bi in zip(a, b))
    from ase.utils.xrdebye import waasmaier

    if symbol not in waasmaier:  # scaled carbon shape: fine for peak positions, rough for intensities
        return atomic_numbers[symbol] / 6.0 * form_factor("C", s_half)
    abc = waasmaier[symbol]
    return abc[10] + sum(abc[2 * i] * np.exp(-abc[2 * i + 1] * s2) for i in range(5))


@dataclass
class Peak:
    two_theta: float
    hkl: tuple[int, int, int]
    d: float
    intensity: float
    hkl_primitive: tuple[float, float, float] | None = None
    """Indices in the primitive cell when the structure is a known supercell (fractional = superstructure)."""


@dataclass
class Pattern:
    two_theta: np.ndarray
    intensity: np.ndarray
    peaks: list[Peak]
    wavelength: float

    def strongest(self, n: int = 5) -> list[Peak]:
        return sorted(self.peaks, key=lambda p: -p.intensity)[:n]

    def plot(self, ax=None, **kw):
        import matplotlib.pyplot as plt

        ax = ax or plt.gca()
        ax.plot(self.two_theta, self.intensity, **kw)
        ax.set_xlabel(r"2$\theta$ (deg)")
        ax.set_ylabel("Intensity (a.u.)")
        return ax


def powder_pattern(atoms: Atoms, wavelength: float = 1.5406, two_theta: tuple[float, float] = (2.0, 40.0),
                   step: float = 0.02, fwhm: float = 0.25, normalize: bool = True,
                   b_factor: float = 1.0) -> Pattern:
    """Simulated powder X-ray diffraction pattern.

    ``fwhm`` (degrees 2-theta) stands for instrument plus crystallite-size
    broadening; ``b_factor`` (A^2) is an isotropic Debye-Waller factor.
    Normalised to a maximum of 100 unless ``normalize`` is false, in which case
    intensities are per cell and can be compared between a pristine and a
    defective model of the same cell.

    >>> from frameflaw.build import model_cof
    >>> p = powder_pattern(model_cof("triazine"))
    >>> p.strongest(1)[0].hkl
    (1, 0, 0)
    """
    cell = np.array(atoms.cell)
    rec = np.linalg.inv(cell).T  # rows b_i with a_i . b_j = delta_ij
    smax = 2 * np.sin(np.radians(two_theta[1] / 2)) / wavelength
    hmax = [int(np.ceil(smax * np.linalg.norm(cell[i]))) for i in range(3)]
    frac = atoms.get_scaled_positions()
    symbols = atoms.get_chemical_symbols()
    species = sorted(set(symbols))
    groups = {s: frac[[i for i, x in enumerate(symbols) if x == s]] for s in species}

    peaks: dict[float, Peak] = {}
    for h in range(-hmax[0], hmax[0] + 1):
        for k in range(-hmax[1], hmax[1] + 1):
            for l in range(-hmax[2], hmax[2] + 1):
                if h == k == l == 0:
                    continue
                g = h * rec[0] + k * rec[1] + l * rec[2]
                s = np.linalg.norm(g)
                if s > smax:
                    continue
                theta = np.arcsin(wavelength * s / 2)
                tt = np.degrees(2 * theta)
                if tt < two_theta[0]:
                    continue
                hkl = np.array([h, k, l])
                F = 0j
                for sp, fpos in groups.items():
                    F += form_factor(sp, s / 2) * np.exp(2j * np.pi * fpos @ hkl).sum()
                F *= np.exp(-b_factor * (s / 2) ** 2)
                lp = (1 + np.cos(2 * theta) ** 2) / (np.sin(theta) ** 2 * np.cos(theta))
                inten = float(abs(F) ** 2 * lp)
                key = round(tt, 3)
                if key in peaks:
                    peaks[key].intensity += inten
                    if tuple(hkl) > peaks[key].hkl:
                        peaks[key].hkl = tuple(int(x) for x in hkl)
                else:
                    peaks[key] = Peak(tt, tuple(int(x) for x in hkl), 1 / s, inten)
    x = np.arange(two_theta[0], two_theta[1] + step / 2, step)
    y = np.zeros_like(x)
    sigma = fwhm / (2 * np.sqrt(2 * np.log(2)))
    for p in peaks.values():
        y += p.intensity * np.exp(-0.5 * ((x - p.two_theta) / sigma) ** 2)
    plist = sorted(peaks.values(), key=lambda p: p.two_theta)
    if normalize and y.max() > 0:
        scale = 100.0 / y.max()
        y *= scale
        for p in plist:
            p.intensity *= scale
    # report hkl with non-negative leading index
    reps = atoms.info.get("supercell")
    for p in plist:
        p.hkl = _positive(p.hkl)
        if reps:
            p.hkl_primitive = tuple(round(h / r, 3) for h, r in zip(p.hkl, reps))
    return Pattern(x, y, [p for p in plist if p.intensity > 1e-6], wavelength)


def _positive(hkl: tuple[int, int, int]) -> tuple[int, int, int]:
    for v in hkl:
        if v != 0:
            return hkl if v > 0 else tuple(-x for x in hkl)
    return hkl


def pattern_similarity(a: Pattern, b: Pattern) -> float:
    """Pearson correlation of two patterns on the same 2-theta grid (1 = identical shape)."""
    if a.two_theta.shape != b.two_theta.shape or not np.allclose(a.two_theta, b.two_theta):
        yb = np.interp(a.two_theta, b.two_theta, b.intensity)
    else:
        yb = b.intensity
    return float(np.corrcoef(a.intensity, yb)[0, 1])


# ---------------------------------------------------------------------- pores


@dataclass
class PoreMetrics:
    largest_cavity_diameter: float
    """Diameter (A) of the largest sphere that fits between atoms (vdW surfaces)."""
    void_fraction: float
    """Fraction of the cell volume outside all vdW spheres (probe radius 0)."""
    accessible_fraction: float
    """Fraction reachable by the centre of a probe of radius ``probe``."""
    probe: float
    grid_spacing: float

    def as_dict(self) -> dict:
        return {k: round(v, 4) if isinstance(v, float) else v for k, v in self.__dict__.items()}


def clearance_grid(atoms: Atoms, spacing: float = 0.4, radii: dict[str, float] | None = None
                   ) -> tuple[np.ndarray, np.ndarray]:
    """Distance from each grid point to the nearest vdW surface (negative inside atoms)."""
    from scipy.spatial import cKDTree

    cell = np.array(atoms.cell)
    n = [max(2, int(np.ceil(np.linalg.norm(cell[i]) / spacing))) for i in range(3)]
    f = np.stack(np.meshgrid(*[np.arange(m) / m for m in n], indexing="ij"), -1).reshape(-1, 3)
    pts = f @ cell
    shifts = np.array([[i, j, k] for i in (-1, 0, 1) for j in (-1, 0, 1) for k in (-1, 0, 1)]) @ cell
    best = np.full(len(pts), np.inf)
    for sym in set(atoms.get_chemical_symbols()):
        r = (radii or {}).get(sym, vdw_radii[atomic_numbers[sym]])
        pos = atoms.positions[[a.index for a in atoms if a.symbol == sym]]
        images = (pos[None, :, :] + shifts[:, None, :]).reshape(-1, 3)
        d, _ = cKDTree(images).query(pts)
        best = np.minimum(best, d - r)
    return pts, best


def pore_metrics(atoms: Atoms, probe: float = 1.86, spacing: float = 0.4) -> PoreMetrics:
    """Largest cavity diameter and void fractions on a real-space grid.

    The default probe radius (1.86 A) is that of N2, matching BET measurements.

    >>> from frameflaw.build import model_cof
    >>> round(pore_metrics(model_cof("triazine")).largest_cavity_diameter)
    9
    """
    _, c = clearance_grid(atoms, spacing)
    return PoreMetrics(float(2 * c.max()), float((c > 0).mean()), float((c > probe).mean()), probe, spacing)
