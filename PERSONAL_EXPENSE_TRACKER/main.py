try:
    from .expense_tracker import ExpenseTracker
except ImportError:
    from expense_tracker import ExpenseTracker


def print_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return
    print("\nID | Expense | Amount | Category")
    print("-" * 48)
    for item in expenses:
        print(f'{item["id"]} | {item["name"]} | ₹{item["amount"]:.2f} | {item["category"]}')


def main():
    try:
        tracker = ExpenseTracker()
    except ValueError as exc:
        print(f"Could not load expense data: {exc}")
        return

    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Category Summary")
        print("5. Delete Expense")
        print("6. Update Expense")
        print("7. Search by Category")
        print("8. Exit")
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                tracker.add_expense(
                    input("Expense name: "),
                    input("Amount: "),
                    input("Category: "),
                )
                print("Expense added successfully.")

            elif choice == "2":
                print_expenses(tracker.list_expenses())

            elif choice == "3":
                print(f'Total Expense: ₹{tracker.total_expenses():.2f}')

            elif choice == "4":
                summary = tracker.category_summary()
                if not summary:
                    print("No category data available.")
                for category, amount in summary.items():
                    print(f"{category}: ₹{amount:.2f}")

            elif choice == "5":
                expense_id = int(input("Expense ID to delete: "))
                removed = tracker.delete_expense(expense_id)
                print(f'Deleted: {removed["name"]}' if removed else "Expense ID not found.")

            elif choice == "6":
                expense_id = int(input("Expense ID to update: "))
                name = input("New expense name: ")
                amount = input("New amount: ")
                category = input("New category: ")
                print("Expense updated." if tracker.update_expense(expense_id, name, amount, category)
                      else "Expense ID not found.")

            elif choice == "7":
                category = input("Category to search: ")
                print_expenses(tracker.search_by_category(category))

            elif choice == "8":
                print("Thank you for using Expense Tracker.")
                break

            else:
                print("Please choose a valid option (1-8).")

        except (ValueError, OSError) as exc:
            print(f"Operation failed: {exc}")


if __name__ == "__main__":
    main()
