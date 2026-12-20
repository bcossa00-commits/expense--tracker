from datetime import date
from decimal import Decimal
import database
from transactions import ask_amount

WARNING_LEVEL = Decimal("0.8")  # warn when 80% of a budget is used


def this_month():
    return date.today().strftime("%Y-%m")


def get_status(spent, limit):
    """Return a short status label for one budget."""
    if spent > limit:
        return "OVER BUDGET!"
    if spent >= limit * WARNING_LEVEL:
        return "Warning: 80% used"
    return "OK"


def total_spent(month, category, currency):
    rows = database.get_expenses(month, category, currency)
    return sum((Decimal(r["amount"]) for r in rows), Decimal("0.00"))


def set_budget(currency):
    month = this_month()
    category = input("Category: ").strip()
    if not category:
        print("Category can't be empty.")
        return
    amount = ask_amount()
    database.set_budget(month, category, amount, currency)
    print(f"Budget for {category} in {month} set to {currency} {amount}.")


def budget_status(currency):
    month = this_month()
    budgets = database.get_budgets(month, currency)
    if not budgets:
        print(f"No budgets set for {month} in {currency}.")
        return
    print(f"Budgets for {month} ({currency}):")
    for b in budgets:
        limit = Decimal(b["amount"])
        spent = total_spent(month, b["category"], currency)
        left = limit - spent
        status = get_status(spent, limit)
        print(f"  {b['category']:<12} spent {spent:>10} of {limit:>10}  "
              f"left {left:>10}  {status}")
