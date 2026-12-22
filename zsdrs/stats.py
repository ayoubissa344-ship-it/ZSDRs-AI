"""Deterministic bootstrap confidence intervals."""
import random


def mean_ci(values, level=0.95, rounds=2000, seed=0):
    if not values:
        return None
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(rng.choices(values, k=n)) / n for _ in range(rounds))
    tail = (1 - level) / 2
    return {"mean": round(sum(values) / n, 4), "low": round(means[int(tail * rounds)], 4),
            "high": round(means[int((1 - tail) * rounds) - 1], 4), "n": n}
