# Delivery Earnings Calculator

Calculates delivery courier earnings (Bolt Food and similar) from a
CSV export: total earnings, weighted average earnings per hour, the
best-performing shift, and a forecast of how many more shifts are
needed to hit a target amount (e.g. rent).

## Installation

Standard library only (Python 3.10+).

## CSV format

```csv
date,hours,orders,earnings
2026-07-01,5.5,12,1850
2026-07-02,4.0,8,1200
```

## Usage

```bash
python earnings.py shifts.csv
python earnings.py shifts.csv --target 15000
```

Example output:

```
Shifts processed: 2
Total earned: 3050.00
Average earnings per hour: 320.53
Best shift: 2026-07-01 — 336.36/hour

Target: 15000.00
Already earned: 3050.00
Shifts still needed (approx): 8
```

## Tests

```bash
pip install pytest
pytest -v
```

## What this project demonstrates

- A real personal use case — not an abstract todo list, so there's a
  genuine story to tell in an interview
- Working with CSV, dataclasses, and handling malformed rows in the
  data
- Weighted averages and forecasting based on historical data
- Extends naturally: add visualizations, weekly reports, or a Google
  Sheets integration
