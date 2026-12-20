from transactions import add_transaction, view_transactions, edit_transaction, delete_transaction
from database import init_db
from budgets import set_budget, budget_status
from reports import monthly_report, monthly_trend

def choose_currency():
    while True:
        answer = input("Currency (1 = BWP, 2 = MZN): ").strip()
        if answer == "1":
            return "BWP"
        if answer == "2":
            return "MZN"
        print("Please type 1 or 2.")


def show_menu():
    print()
    print("=== Expense Tracker ===")
    print("1. Add transaction")
    print("2. View transactions")
    print("3. Edit transaction")
    print("4. Delete transaction")
    print("5. Set budget")
    print("6. View budget status")
    print("7. Monthly report")
    print("8. Monthly trend")
    print("9. Exit")


def main():
    init_db()  # creates expenses.db and the table if they don't exist
    currency = choose_currency()

    while True:
        show_menu()
        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            add_transaction(currency)
        elif choice == "2":
            view_transactions(currency)
        elif choice == "3":
            edit_transaction(currency)
        elif choice == "4":
            delete_transaction(currency)
        elif choice == "5":
            set_budget(currency)
        elif choice == "6":
            budget_status(currency)
        elif choice == "7":
            monthly_report(currency)
        elif choice == "8":
            monthly_trend(currency)
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print(f"'{choice}' is not an option. Please type a number from 1 to 9.")

if __name__ == "__main__":
    main()