#!/usr/bin/env python3
"""
MSME AI Cash Flow Forecaster
Simple starter script for Indian MSMEs.

Demonstrates:
- Calculating expected payment dates based on historical delays
- Weekly cash inflow projection
- Shortfall detection against fixed costs

No external dependencies required.
"""

from datetime import datetime, timedelta
from collections import defaultdict

# Sample invoice data typical for an Indian MSME
# (customer, amount_inr, invoice_date, payment_terms_days, avg_delay_days)
INVOICES = [
    ("Reliance Retail", 450000, "2026-11-15", 45, 12),
    ("Tata Croma", 280000, "2026-11-20", 30, 8),
    ("Local Distributor - Pune", 95000, "2026-11-28", 15, 5),
    ("Amazon India", 320000, "2026-12-01", 30, 10),
    ("BigBasket", 175000, "2026-12-03", 21, 7),
]

# Sample fixed weekly outflows (salaries, rent, utilities, GST estimate)
FIXED_WEEKLY_OUTFLOW = 180000  # INR


def parse_date(date_str: str) -> datetime:
    return datetime.strptime(date_str, "%Y-%m-%d")


def forecast_cashflow():
    print("=" * 60)
    print("MSME AI Cash Flow Forecaster — Demo")
    print("=" * 60)
    print()

    today = datetime(2026, 12, 3)  # Fixed for reproducibility
    weekly_inflows = defaultdict(float)

    print("Expected Receipts:")
    print("-" * 60)
    print(f"{'Customer':<25} {'Amount':>12} {'Due':>12} {'Expected':>12} {'Delay':>6}")
    print("-" * 60)

    for customer, amount, inv_date_str, terms, avg_delay in INVOICES:
        inv_date = parse_date(inv_date_str)
        due_date = inv_date + timedelta(days=terms)
        expected_date = due_date + timedelta(days=avg_delay)

        # Bucket into week starting Monday
        week_start = expected_date - timedelta(days=expected_date.weekday())
        week_key = week_start.strftime("%Y-%m-%d")
        weekly_inflows[week_key] += amount

        print(f"{customer:<25} {amount:>12,.0f} {due_date.strftime('%d-%b'):>12} "
              f"{expected_date.strftime('%d-%b'):>12} {avg_delay:>5}d")

    print()
    print("Weekly Cash Flow Projection (next ~8 weeks):")
    print("-" * 60)
    print(f"{'Week Starting':<15} {'Inflows':>12} {'Outflows':>12} {'Net':>12} {'Status':>10}")
    print("-" * 60)

    # Generate next 8 weeks from today
    current = today - timedelta(days=today.weekday())  # Start of current week
    shortfall_weeks = []

    for i in range(8):
        week_key = current.strftime("%Y-%m-%d")
        inflow = weekly_inflows.get(week_key, 0)
        net = inflow - FIXED_WEEKLY_OUTFLOW
        status = "SHORTFALL" if net < 0 else "OK"
        if net < 0:
            shortfall_weeks.append((week_key, abs(net)))

        print(f"{week_key:<15} {inflow:>12,.0f} {FIXED_WEEKLY_OUTFLOW:>12,.0f} "
              f"{net:>12,.0f} {status:>10}")
        current += timedelta(days=7)

    print()
    if shortfall_weeks:
        print("⚠️  Potential Shortfalls Detected:")
        for week, amount in shortfall_weeks:
            print(f"  • Week of {week}: ₹{amount:,.0f} shortfall — consider early collections or short-term credit")
    else:
        print("✅ No shortfalls projected in the next 8 weeks with current data.")

    print()
    print("Tip: Replace sample data with your real invoices + historical payment delays.")
    print("=" * 60)


if __name__ == "__main__":
    forecast_cashflow()
