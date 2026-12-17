import database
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


def add_transaction(currency):
    t_type = ask_type()
    amount = ask_amount()
    category = input("Category: ").strip() or "Other"
    description = input("Description: ").strip()
    database.add_transaction(date.today().isoformat(), t_type, description,
                             category, amount, currency)
    print("Transaction added.")


def view_transactions(currency):
    transactions = database.get_all_transactions()
    if not transactions:
        print("No transactions yet.")
        return
    for t in transactions:
        sign = "+" if t["type"] == "income" else "-"
        amount = Decimal(t["amount"])
        print(f"{t['id']:>3}  {t['date']}  {sign}{t['currency']} {amount:>10}  "
              f"{t['category']:<12} {t['description']}")

def next_id(transactions):
    if not transactions:
        return 1
    return max(t["id"] for t in transactions) + 1


def find_transaction():
    text = input("Transaction ID: ").strip()
    try:
        wanted = int(text)
    except ValueError:
        print("Please enter a number.")
        return None
    t = database.get_transaction(wanted)
    if t is None:
        print(f"No transaction with ID {wanted}.")
    return t

def edit_transaction(currency):
    view_transactions(currency)
    t = find_transaction()
    if t is None:
        return
    print("Press Enter to keep the current value.")
    amount = Decimal(t["amount"])
    new_amount = input(f"Amount [{amount}]: ").strip()
    if new_amount:
        try:
            value = Decimal(new_amount)
            if value > 0:
                amount = value.quantize(Decimal("0.01"))
            else:
                print("Amount must be greater than zero. Kept the old amount.")
        except InvalidOperation:
            print("Not a number. Kept the old amount.")
    category = input(f"Category [{t['category']}]: ").strip() or t["category"]
    description = input(f"Description [{t['description']}]: ").strip() or t["description"]
    database.update_transaction(t["id"], amount, category, description)
    print("Transaction updated.")


def find_transaction():
    text = input("Transaction ID: ").strip()
    try:
        wanted = int(text)
    except ValueError:
        print("Please enter a number.")
        return None
    t = database.get_transaction(wanted)
    if t is None:
        print(f"No transaction with ID {wanted}.")
    return t

def delete_transaction(currency):
    view_transactions(currency)
    t = find_transaction()
    if t is None:
        return
    confirm = input(f"Delete {t['description']} ({t['amount']})? (y/n): ").strip().lower()
    if confirm == "y":
        database.delete_transaction(t["id"])
        print("Transaction deleted.")
    else:
        print("Cancelled.")