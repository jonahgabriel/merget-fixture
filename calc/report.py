"""Plain-text reports."""

from calc.ops import sum_items


def render_report(items: list[float]) -> str:
    return f"total={sum_items(items):.2f}"
