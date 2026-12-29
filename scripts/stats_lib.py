"""Small statistics helpers (numpy only). Tested in tests/test_stats.py."""
import math
import numpy as np

SEED = 20261229


def wilson(k, n, z=1.959964):
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def boot_ci(values, stat=np.mean, reps=10000, seed=SEED):
    """95% percentile bootstrap over the units in `values` (here: questions)."""
    v = np.asarray(values, dtype=float)
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(v), size=(reps, len(v)))
    s = np.array([stat(v[i]) for i in idx])
    return float(np.percentile(s, 2.5)), float(np.percentile(s, 97.5))


def cohen_kappa(a, b):
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    po = float(np.mean(a == b))
    pe = float(a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean()))
    return float("nan") if pe == 1 else (po - pe) / (1 - pe)


def boot_kappa_ci(a, b, reps=5000, seed=SEED):
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    rng = np.random.default_rng(seed)
    ks = []
    for _ in range(reps):
        i = rng.integers(0, len(a), len(a))
        k = cohen_kappa(a[i], b[i])
        if not math.isnan(k):
            ks.append(k)
    return float(np.percentile(ks, 2.5)), float(np.percentile(ks, 97.5))


def brier(prob, outcome):
    p, o = np.asarray(prob, float), np.asarray(outcome, float)
    return float(np.mean((p - o) ** 2))
