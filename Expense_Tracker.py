import json
import os

FILE_NAME = "expenses.json"

# Load existing expenses
if os.path.exists(FILE_NAME):
    with open(FILE_NAME, "r") as file:
        expenses = json.load(file)
else:
    expenses = []

def add_expense(amount, category):
    expenses.append({"amount": amount, "category": category})
    save_expenses()

def view_expenses():
    for idx, expense in enumerate(expenses, start=1):
        print(f"{idx}. {expense['category']} - ₹{expense['amount']}")

def summary():
    totals = {}
    for expense in expenses:
        cat = expense["category"]
        totals[cat] = totals.get(cat, 0) + expense["amount"]
    for cat, total in totals.items():
        print(f"{cat}: ₹{total}")

def save_expenses():
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file)

# CLI Menu
while True:
    print("\n--- Personal Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Summary")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        amount = float(input("Enter amount: "))
        category = input("Enter category (Food/Travel/Other): ")
        add_expense(amount, category)
        print("Expense added!")
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        summary()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.")
