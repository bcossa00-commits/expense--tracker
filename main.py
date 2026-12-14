def show_menu():
    print()
    print("=== Expense Tracker ===")
    print("1. Add transaction")
    print("2. View transactions")
    print("3. Edit transaction")
    print("4. Delete transaction")
    print("5. Exit")


def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            print("Add transaction: coming in Stage 2.")
        elif choice == "2":
            print("View transactions: coming in Stage 2.")
        elif choice == "3":
            print("Edit transaction: coming in Stage 2.")
        elif choice == "4":
            print("Delete transaction: coming in Stage 2.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print(f"'{choice}' is not an option. Please type a number from 1 to 5.")


if __name__ == "__main__":
    main()