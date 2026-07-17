"""
Delivery Earnings Calculator
Computes courier earnings from a CSV shift export and forecasts how
many shifts are needed to hit a target amount (e.g. rent).

CSV format (a header row is recommended but not required):
    date,hours,orders,earnings
    2026-07-01,5.5,12,1850
    2026-07-02,4.0,8,1200

Usage:
    python earnings.py shifts.csv
    python earnings.py shifts.csv --target 15000
"""
import argparse
import csv
import math
from dataclasses import dataclass
from datetime import date


@dataclass
class Shift:
    shift_date: date
    hours: float
    orders: int
    earnings: float

    @property
    def earnings_per_hour(self) -> float:
        return self.earnings / self.hours if self.hours else 0.0

    @property
    def earnings_per_order(self) -> float:
        return self.earnings / self.orders if self.orders else 0.0


def load_shifts(csv_path: str) -> list[Shift]:
    """Loads shifts from a CSV file. Skips rows with invalid data."""
    shifts = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                shifts.append(
                    Shift(
                        shift_date=date.fromisoformat(row["date"]),
                        hours=float(row["hours"]),
                        orders=int(row["orders"]),
                        earnings=float(row["earnings"]),
                    )
                )
            except (KeyError, ValueError):
                continue  # skip malformed rows
    return shifts


def total_earnings(shifts: list[Shift]) -> float:
    return sum(s.earnings for s in shifts)


def average_per_hour(shifts: list[Shift]) -> float:
    """Average earnings per hour across all shifts, weighted by hours worked."""
    total_hours = sum(s.hours for s in shifts)
    if not total_hours:
        return 0.0
    return total_earnings(shifts) / total_hours


def best_shift(shifts: list[Shift]) -> Shift | None:
    """Returns the shift with the highest earnings per hour."""
    if not shifts:
        return None
    return max(shifts, key=lambda s: s.earnings_per_hour)


def shifts_needed_for_target(shifts: list[Shift], target: float) -> int:
    """
    Estimates how many more shifts (at average performance) are needed
    to reach `target`.
    """
    if not shifts:
        raise ValueError("No shift data available for forecasting")

    avg_per_shift = total_earnings(shifts) / len(shifts)
    if avg_per_shift <= 0:
        raise ValueError("Average earnings per shift is zero or negative")

    remaining = max(target - total_earnings(shifts), 0)
    if remaining == 0:
        return 0

    return math.ceil(remaining / avg_per_shift)


def print_report(shifts: list[Shift], target: float | None = None) -> None:
    print(f"Shifts processed: {len(shifts)}")
    print(f"Total earned: {total_earnings(shifts):.2f}")
    print(f"Average earnings per hour: {average_per_hour(shifts):.2f}")

    best = best_shift(shifts)
    if best:
        print(f"Best shift: {best.shift_date} — {best.earnings_per_hour:.2f}/hour")

    if target is not None:
        needed = shifts_needed_for_target(shifts, target)
        print(f"\nTarget: {target:.2f}")
        print(f"Already earned: {total_earnings(shifts):.2f}")
        print(f"Shifts still needed (approx): {needed}")


def main():
    parser = argparse.ArgumentParser(description="Delivery earnings calculator")
    parser.add_argument("csv_file", help="Path to the CSV file with shifts")
    parser.add_argument("--target", type=float, help="Target amount (e.g. rent)")
    args = parser.parse_args()

    shifts = load_shifts(args.csv_file)
    if not shifts:
        print("Could not load any shifts. Check the CSV format.")
        return

    print_report(shifts, args.target)


if __name__ == "__main__":
    main()
