import pytest

from frameflaw.analysis import form_factor, pattern_similarity, pore_metrics, powder_pattern
from frameflaw.build import model_cof


def test_form_factors_at_zero_angle():
    for el, z in (("H", 1), ("B", 5), ("C", 6), ("N", 7), ("O", 8), ("Co", 27)):
        assert form_factor(el, 0.0) == pytest.approx(z, abs=0.05)


@pytest.mark.parametrize("name,a", [("imine", 24.14), ("triazine", 14.62)])
def test_first_peak_is_100(name, a):
    p = powder_pattern(model_cof(name))
    top = p.strongest(1)[0]
    assert top.hkl == (1, 0, 0)
    assert top.d == pytest.approx(a * 3**0.5 / 2, rel=1e-3)


def test_similarity_of_identical_patterns():
    p = powder_pattern(model_cof("boronate"))
    assert pattern_similarity(p, p) == pytest.approx(1.0)


def test_pore_metrics_ranking():
    big = pore_metrics(model_cof("imine"))
    small = pore_metrics(model_cof("triazine"))
    assert big.largest_cavity_diameter > small.largest_cavity_diameter > 5
    assert 0 < small.accessible_fraction < small.void_fraction < 1


def test_supercell_peaks_are_indexed_in_the_primitive_cell():
    from frameflaw.build import supercell

    p = powder_pattern(supercell(model_cof("triazine"), (2, 2, 1)))
    top = p.strongest(1)[0]
    assert sorted(abs(x) for x in top.hkl_primitive) == [0, 0, 1]
