from calc.ops import compute_total


def test_negatives_are_ignored() -> None:
    assert compute_total([1.0, -5.0, 2.0]) == 3.0
