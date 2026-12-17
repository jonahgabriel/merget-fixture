from calc import ops


def test_total_of_empty_is_zero() -> None:
    assert ops.compute_total([]) == 0.0
