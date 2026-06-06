def add_expense(expenses):
    expense_name = input("Enter Expense Name: ")
    category = input("Enter Category: ")

    try:
        amount = float(input("Enter Amount: ₹"))

        expense = {
            "name": expense_name,
            "category": category,
            "amount": amount
        }

        expenses.append(expense)
        print("✅ Expense added successfully!")

    except ValueError:
        print("❌ Please enter a valid amount.")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n----- Expense List -----")

    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index}. {expense['name']} | "
            f"{expense['category']} | "
            f"₹{expense['amount']:.2f}"
        )


def calculate_total(expenses):
    total = sum(expense["amount"] for expense in expenses)
    print(f"\n💰 Total Expense: ₹{total:.2f}")


def main():
    expenses = []

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Calculate Total Expense")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense(expenses)

        elif choice == "2":
            view_expenses(expenses)

        elif choice == "3":
            calculate_total(expenses)

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()