from datetime import date
from decimal import Decimal, InvalidOperation


def ask_amount():
    while True:
        text = input("Amount: ").strip()
        try:
            amount = Decimal(text)
        except InvalidOperation:
            print("Please enter a number, like 85.50")
            continue
        if amount <= 0:
            print("Amount must be greater than zero.")
            continue
        return amount.quantize(Decimal("0.01"))


def ask_type():
    while True:
        answer = input("Type (i = income, e = expense): ").strip().lower()
        if answer == "i":
            return "income"
        if answer == "e":
            return "expense"
        print("Please type i or e.")


def add_transaction(transactions):
    t_type = ask_type()
    amount = ask_amount()
    category = input("Category: ").strip() or "Other"
    description = input("Description: ").strip()

    transaction = {
        "id": len(transactions) + 1,
        "type": t_type,
        "amount": amount,
        "category": category,
        "description": description,
        "date": date.today().isoformat(),
    }
    transactions.append(transaction)
    print("Transaction added.")


def view_transactions(transactions, currency):
    if not transactions:
        print("No transactions yet.")
        return
    for t in transactions:
        sign = "+" if t["type"] == "income" else "-"
        print(f"{t['id']:>3}  {t['date']}  {sign}{currency} {t['amount']:>10}  "
              f"{t['category']:<12} {t['description']}")