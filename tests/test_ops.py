from calc import ops


def test_total_of_empty_is_zero() -> None:
    assert ops.sum_items([]) == 0.0
