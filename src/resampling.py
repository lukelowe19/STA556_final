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


def percentile_interval(
    replicates: np.ndarray,
    level: float = 0.95
) -> tuple[float, float]:
    """Return the percentile interval of a bootstrap distribution."""
    tail = (1 - level) / 2
    lower, upper = np.quantile(replicates, [tail, 1 - tail])
    return lower, upper


def fit_least_squares(
    X: np.ndarray,
    y: np.ndarray
) -> np.ndarray:
    """Return least-squares coefficients for y ~ X @ beta."""
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    return beta


def bootstrap_coefficients(
    X: np.ndarray,
    y: np.ndarray,
    n_boot: int,
    rng: np.random.Generator
) -> np.ndarray:
    """Resample patients (rows) with replacement and refit.

    Returns an array of shape (n_boot, number of coefficients).
    """
    n = len(y)
    results = np.empty((n_boot, X.shape[1]))
    for b in range(n_boot):
        rows = rng.choice(n, size=n, replace=True)
        results[b] = fit_least_squares(X[rows], y[rows])
    return results