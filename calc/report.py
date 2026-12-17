"""Plain-text reports."""

from calc.ops import compute_total


def render_report(items: list[float]) -> str:
    return f"total={compute_total(items):.2f}"
