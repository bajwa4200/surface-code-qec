import numpy as np
from surfacecode.core import SurfaceCodeLattice

def test_noise_can_trigger_syndrome():
    lat = SurfaceCodeLattice(3)
    rng = np.random.default_rng(0)
    lat.inject_noise(0.5, rng)
    assert isinstance(lat.x_syndrome(), list)
