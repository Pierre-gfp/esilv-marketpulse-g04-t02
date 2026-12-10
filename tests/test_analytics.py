import pytest

from analytics import align_series, calculate_base_100, calculate_period_return


def test_align_series_keeps_common_dates_in_order():
    instrument = [{"date": "2026-09-03"}, {"date": "2026-09-01"}, {"date": "2026-09-02"}]
    benchmark = [{"date": "2026-09-02"}, {"date": "2026-09-03"}, {"date": "2026-09-04"}]

    result = align_series(instrument, benchmark)

    assert result == ([instrument[2], instrument[0]], [benchmark[0], benchmark[1]])


def test_period_return_from_80_to_100_is_25_percent():
    prices = [{"close": 80}, {"close": 100}]
    assert calculate_period_return(prices) == pytest.approx(25.0)


def test_base_100_with_one_price_starts_at_100():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 80}]
    assert calculate_base_100(prices) == [{"date": "2026-09-01", "ticker": "AAPL", "value": 100.0}]


def test_period_return_with_zero_starting_price_raises():
    with pytest.raises(ZeroDivisionError):
        calculate_period_return([{"close": 0}, {"close": 100}])
