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
         "id": next_id(transactions),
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

def next_id(transactions):
    if not transactions:
        return 1
    return max(t["id"] for t in transactions) + 1


def find_transaction(transactions):
    text = input("Transaction ID: ").strip()
    try:
        wanted = int(text)
    except ValueError:
        print("Please enter a number.")
        return None
    for t in transactions:
        if t["id"] == wanted:
            return t
    print(f"No transaction with ID {wanted}.")
    return None


def edit_transaction(transactions, currency):
    view_transactions(transactions, currency)
    t = find_transaction(transactions)
    if t is None:
        return
    print("Press Enter to keep the current value.")
    new_amount = input(f"Amount [{t['amount']}]: ").strip()
    if new_amount:
        try:
            amount = Decimal(new_amount)
            if amount > 0:
                t["amount"] = amount.quantize(Decimal("0.01"))
            else:
                print("Amount must be greater than zero. Kept the old amount.")
        except InvalidOperation:
            print("Not a number. Kept the old amount.")
    t["category"] = input(f"Category [{t['category']}]: ").strip() or t["category"]
    t["description"] = input(f"Description [{t['description']}]: ").strip() or t["description"]
    print("Transaction updated.")


def delete_transaction(transactions, currency):
    view_transactions(transactions, currency)
    t = find_transaction(transactions)
    if t is None:
        return
    confirm = input(f"Delete {t['description']} ({t['amount']})? (y/n): ").strip().lower()
    if confirm == "y":
        transactions.remove(t)
        print("Transaction deleted.")
    else:
        print("Cancelled.")