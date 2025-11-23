def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount!")
        return

    category = input("Enter category (food, travel, shopping, etc.): ")
    date = input("Enter date (DD-MM-YYYY): ")

    expenses.append({
        "amount": amount,
        "category": category.lower(),
        "date": date
    })
    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    for exp in expenses:
        print(f"{exp['date']} - {exp['category']} - Rs.{exp['amount']}")


def total_expenses(expenses):
    return sum(exp["amount"] for exp in expenses)


def category_summary(expenses):
    summary = {}

    for exp in expenses:
        summary[exp["category"]] = summary.get(exp["category"], 0) + exp["amount"]

    for cat, total in summary.items():
        print(f"{cat}: Rs.{total}")


def highest_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    high = max(expenses, key=lambda x: x["amount"])
    print("Highest:", high["category"], "-", high["amount"])


def lowest_expense(expenses):
    if not expenses:
        print("No expenses recorded.")
        return

    low = min(expenses, key=lambda x: x["amount"])
    print("Lowest:", low["category"], "-", low["amount"])