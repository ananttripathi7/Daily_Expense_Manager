from expense_manager import (
    add_expense,
    view_expenses,
    total_expenses,
    category_summary,
    highest_expense,
    lowest_expense
)

expenses = []

def menu():
    print("\n----- DAILY EXPENSE TRACKER -----")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. View Category Summary")
    print("5. Highest & Lowest Expense")
    print("6. Exit")

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense(expenses)

    elif choice == "2":
        view_expenses(expenses)

    elif choice == "3":
        print("Total Spending:", total_expenses(expenses))

    elif choice == "4":
        category_summary(expenses)

    elif choice == "5":
        highest_expense(expenses)
        lowest_expense(expenses)

    elif choice == "6":
        print("Thank you for using Daily Expense Tracker!")
        break

    else:
        print("Invalid input. Please try again.")