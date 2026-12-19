from calc.ops import sum_items


def test_total_is_rounded_to_two_places() -> None:
    assert sum_items([0.1, 0.2, 0.333]) == 0.63
