from transactions import add_transaction, view_transactions, edit_transaction, delete_transaction
from database import init_db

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
    print("5. Exit")


def main():
    init_db()  # creates expenses.db and the table if they don't exist
    currency = choose_currency()
    transactions = []

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_transaction(transactions)
        elif choice == "2":
            view_transactions(transactions, currency)
        elif choice == "3":
            edit_transaction(transactions, currency)
        elif choice == "4":
            delete_transaction(transactions, currency)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print(f"'{choice}' is not an option. Please type a number from 1 to 5.")

if __name__ == "__main__":
    main()