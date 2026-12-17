"""Summaries built on the arithmetic helpers."""

from calc import ops


def summarize(items: list[float]) -> str:
    return f"{len(items)} items, total {ops.compute_total(items):.1f}"
