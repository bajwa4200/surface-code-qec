import numpy as np

class SurfaceCodeLattice:
    """Minimal surface-code style stabilizer check on a 3x3 data patch."""

    def __init__(self, size: int = 3) -> None:
        self.size = size
        self.data = np.zeros((size, size), dtype=int)

    def inject_noise(self, p: float, rng: np.random.Generator | None = None) -> int:
        rng = rng or np.random.default_rng()
        flips = rng.random(self.data.shape) < p
        self.data ^= flips.astype(int)
        return int(flips.sum())

    def x_syndrome(self) -> list[int]:
        s: list[int] = []
        for r in range(self.size - 1):
            for c in range(self.size - 1):
                block = self.data[r : r + 2, c : c + 2].sum()
                s.append(int(block % 2))
        return s

    def has_syndrome(self) -> bool:
        return any(self.x_syndrome())
