# Employer-facing description

## Short repo description (GitHub, ~350 chars)

A Python earnings calculator for delivery couriers: analyzes a CSV
shift export, computes weighted average hourly earnings, and forecasts
how many shifts are needed to hit a financial target. A personal
project solving a real problem.

## Resume bullet point

- Built a financial analysis tool in Python for processing CSV data:
  computed weighted average hourly earnings, identified the
  best-performing shift, and forecasted the number of shifts needed
  to reach a target amount
- Implemented resilient CSV parsing — malformed rows are skipped
  without crashing the program, important when working with messy
  real-world data

## What to say in an interview

- This is a personal pet project that solves a real problem of mine —
  that's a strong interview story: not an abstract "todo app," but a
  concrete question (how many shifts to cover rent) with a concrete
  answer
- Point out the weighted average (`earnings / hours`, not a plain
  arithmetic mean across shifts) — shows you understand why this
  matters for a fair hourly rate when shift lengths vary
- If asked "how would you extend it" — suggest: weekly/monthly trends,
  visualization with matplotlib, exporting reports to Excel, or a
  Google Sheets API integration for automatic sync
