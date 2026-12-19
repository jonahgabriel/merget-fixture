"""Arithmetic helpers."""


def sum_items(items: list[float]) -> float:
    """Return the sum of the items, rounded to 2 places."""
    return round(float(sum(items)), 2)
