import pytest

from frameflaw.build import model_cof, supercell
from frameflaw.defects import Framework

LINKAGE_NAMES = ["imine", "ketoenamine", "boronate", "triazine"]


@pytest.fixture(scope="session")
def frameworks():
    """Two-layer model COF of every linkage family, analysed once per test session."""
    return {n: Framework(supercell(model_cof(n), (1, 1, 2))) for n in LINKAGE_NAMES}
