from decimal import Decimal
import database
from budgets import this_month

ZERO = Decimal("0.00")
BAR_WIDTH = 20  # characters in the longest bar


# ---------- Calculations (no input/print, so they are easy to test) ----------

def summarize(rows):
    """Total income, total expenses, money left, and spending per category."""
    income = ZERO
    expenses = ZERO
    by_category = {}
    for r in rows:
        amount = Decimal(r["amount"])
        if r["type"] == "income":
            income += amount
        else:
            expenses += amount
            by_category[r["category"]] = by_category.get(r["category"], ZERO) + amount
    # biggest spending first
    by_category = dict(sorted(by_category.items(), key=lambda item: item[1], reverse=True))
    return {
        "income": income,
        "expenses": expenses,
        "left": income - expenses,
        "by_category": by_category,
    }


def percent(part, whole):
    """part as a percentage of whole, rounded to 1 decimal place."""
    if whole == 0:
        return Decimal("0.0")
    return (part / whole * 100).quantize(Decimal("0.1"))


def monthly_totals(rows):
    """Group rows by month: {'2026-12': {'income': ..., 'expenses': ...}}."""
    months = {}
    for r in rows:
        month = r["date"][:7]  # 'YYYY-MM-DD' -> 'YYYY-MM'
        totals = months.setdefault(month, {"income": ZERO, "expenses": ZERO})
        key = "income" if r["type"] == "income" else "expenses"
        totals[key] += Decimal(r["amount"])
    return dict(sorted(months.items()))


def bar(value, biggest):
    """A text bar like '#########' scaled so the biggest value fills BAR_WIDTH."""
    if biggest == 0:
        return ""
    return "#" * int(value / biggest * BAR_WIDTH)


# ---------- Menu actions ----------

def ask_month():
    while True:
        text = input(f"Month YYYY-MM [{this_month()}]: ").strip()
        if not text:
            return this_month()
        if len(text) == 7 and text[4] == "-" and text[:4].isdigit() and text[5:].isdigit() \
                and 1 <= int(text[5:]) <= 12:
            return text
        print("Please type the month like 2026-12.")


def monthly_report(currency):
    month = ask_month()
    rows = database.get_month_transactions(month, currency)
    balance = summarize(database.get_currency_transactions(currency))["left"]

    print(f"\n--- Report for {month} ({currency}) ---")
    if not rows:
        print("No transactions this month.")
        print(f"Balance (all time): {currency} {balance}")
        return

    s = summarize(rows)
    print(f"Income:             {currency} {s['income']:>10}")
    print(f"Expenses:           {currency} {s['expenses']:>10}")
    print(f"Left this month:    {currency} {s['left']:>10}")
    print(f"Balance (all time): {currency} {balance:>10}")

    if s["by_category"]:
        print("\nWhere the money went:")
        biggest = next(iter(s["by_category"].values()))
        for category, amount in s["by_category"].items():
            share = percent(amount, s["expenses"])
            print(f"  {category:<12} {amount:>10} {share:>5}%  {bar(amount, biggest)}")
        top = next(iter(s["by_category"]))
        print(f"\nBiggest spending: {top} ({percent(s['by_category'][top], s['expenses'])}%)")
    if s["income"] > 0:
        print(f"You spent {percent(s['expenses'], s['income'])}% of your income.")


def monthly_trend(currency):
    months = monthly_totals(database.get_currency_transactions(currency))
    if not months:
        print("No transactions yet.")
        return
    print(f"\n--- Income and expenses by month ({currency}) ---")
    print(f"  {'Month':<8} {'Income':>10} {'Expenses':>10} {'Left':>10}")
    for month, t in months.items():
        left = t["income"] - t["expenses"]
        print(f"  {month:<8} {t['income']:>10} {t['expenses']:>10} {left:>10}")
