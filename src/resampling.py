import numpy as np


def bootstrap_statistic(
    data: np.ndarray,
    statistic,
    n_boot: int,
    rng: np.random.Generator
) -> np.ndarray:
    """Return n_boot bootstrap replicates of statistic(data)."""
    results = np.empty(n_boot)
    for b in range(n_boot):
        sample = rng.choice(data, size=len(data), replace=True)
        results[b] = statistic(sample)
    return results