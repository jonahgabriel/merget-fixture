from calc import ops
from calc.report import render_report


def test_report_uses_total() -> None:
    assert render_report([1.0, 2.5]) == "total=3.50"
    assert ops.compute_total([1.0, 2.5]) == 3.5
