from calc.summary import summarize


def test_summarize_counts_and_totals() -> None:
    assert summarize([1.0, 2.0, 3.0]) == "3 items, total 6.0"
