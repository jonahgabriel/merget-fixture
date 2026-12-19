"""Arithmetic helpers."""


def compute_total(items: list[float]) -> float:
    """Return the sum of the items, ignoring negatives."""
    return float(sum(i for i in items if i > 0))
