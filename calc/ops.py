"""Arithmetic helpers."""


def compute_total(items: list[float]) -> float:
    """Return the sum of the items, rounded to 2 places."""
    return round(float(sum(items)), 2)
