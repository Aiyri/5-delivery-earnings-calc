from datetime import date

import pytest

from earnings import (
    Shift,
    load_shifts,
    total_earnings,
    average_per_hour,
    best_shift,
    shifts_needed_for_target,
)


def make_csv(tmp_path, content):
    path = tmp_path / "shifts.csv"
    path.write_text(content, encoding="utf-8")
    return str(path)


def test_shift_earnings_per_hour():
    s = Shift(date(2026, 7, 1), hours=5, orders=10, earnings=1000)
    assert s.earnings_per_hour == 200


def test_shift_earnings_per_hour_zero_hours():
    s = Shift(date(2026, 7, 1), hours=0, orders=0, earnings=0)
    assert s.earnings_per_hour == 0.0


def test_load_shifts_parses_valid_rows(tmp_path):
    csv_content = "date,hours,orders,earnings\n2026-07-01,5.5,12,1850\n2026-07-02,4.0,8,1200\n"
    shifts = load_shifts(make_csv(tmp_path, csv_content))
    assert len(shifts) == 2
    assert shifts[0].orders == 12


def test_load_shifts_skips_broken_rows(tmp_path):
    csv_content = (
        "date,hours,orders,earnings\n"
        "2026-07-01,5.5,12,1850\n"
        "not-a-date,abc,x,y\n"  # broken row
        "2026-07-02,4.0,8,1200\n"
    )
    shifts = load_shifts(make_csv(tmp_path, csv_content))
    assert len(shifts) == 2  # broken row skipped


def test_total_earnings():
    shifts = [
        Shift(date(2026, 7, 1), 5, 10, 1000),
        Shift(date(2026, 7, 2), 4, 8, 800),
    ]
    assert total_earnings(shifts) == 1800


def test_average_per_hour_weighted():
    shifts = [
        Shift(date(2026, 7, 1), 5, 10, 1000),  # 200/hour
        Shift(date(2026, 7, 2), 5, 10, 500),   # 100/hour
    ]
    # weighted average: (1000+500) / (5+5) = 150
    assert average_per_hour(shifts) == 150


def test_average_per_hour_no_shifts():
    assert average_per_hour([]) == 0.0


def test_best_shift_returns_highest_per_hour():
    shifts = [
        Shift(date(2026, 7, 1), 5, 10, 1000),  # 200/hour
        Shift(date(2026, 7, 2), 2, 5, 600),    # 300/hour — best
    ]
    best = best_shift(shifts)
    assert best.shift_date == date(2026, 7, 2)


def test_best_shift_empty_list_returns_none():
    assert best_shift([]) is None


def test_shifts_needed_for_target_basic():
    shifts = [
        Shift(date(2026, 7, 1), 5, 10, 1000),
        Shift(date(2026, 7, 2), 5, 10, 1000),
    ]
    # average shift = 1000, already earned 2000, target 5000 -> 3 shifts needed
    assert shifts_needed_for_target(shifts, 5000) == 3


def test_shifts_needed_for_target_already_met():
    shifts = [Shift(date(2026, 7, 1), 5, 10, 2000)]
    assert shifts_needed_for_target(shifts, 1000) == 0


def test_shifts_needed_for_target_empty_shifts_raises():
    with pytest.raises(ValueError):
        shifts_needed_for_target([], 1000)
