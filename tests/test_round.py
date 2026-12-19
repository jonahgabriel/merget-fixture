from calc.ops import compute_total


def test_total_is_rounded_to_two_places() -> None:
    assert compute_total([0.1, 0.2, 0.333]) == 0.63
