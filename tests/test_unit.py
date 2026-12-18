from calc.unit import celsius_to_fahrenheit


def test_boiling_point() -> None:
    assert celsius_to_fahrenheit(100.0) == 212.0
