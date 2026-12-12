import json
import os

DATA_FILE = "data.json"

# Load saved data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as file:
            return json.load(file)

    return {
        "incomes": [],
        "expenses": []
    }


# Save data
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)


# Get valid amount
def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if amount > 0:
                return amount

            print("Amount must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


# Add expense
def add_expense(data):
    amount = get_amount()

    print("\nCategories:")
    print("1. Food")
    print("2. Transport")
    print("3. Shopping")
    print("4. Education")
    print("5. Other")

    categories = {
        "1": "Food",
        "2": "Transport",
        "3": "Shopping",
        "4": "Education",
        "5": "Other"
    }

    choice = input("Choose category: ")
    category = categories.get(choice, "Other")

    expense = {
        "amount": amount,
        "category": category
    }

    data["expenses"].append(expense)
    save_data(data)

    print("Expense added successfully!")


# Add income
def add_income(data):
    amount = get_amount()

    source = input("Enter income source: ")

    income = {
        "amount": amount,
        "source": source
    }

    data["incomes"].append(income)
    save_data(data)

    print("Income added successfully!")


# Show financial report
def show_report(data):
    total_income = sum(
        income["amount"] for income in data["incomes"]
    )

    total_expense = sum(
        expense["amount"] for expense in data["expenses"]
    )

    balance = total_income - total_expense

    print("\n====== FINANCIAL REPORT ======")
    print(f"Total Income: {total_income:,.2f}")
    print(f"Total Expense: {total_expense:,.2f}")
    print(f"Balance: {balance:,.2f}")

    print("\n====== EXPENSES BY CATEGORY ======")

    categories = {}

    for expense in data["expenses"]:
        category = expense["category"]
        amount = expense["amount"]

        categories[category] = (
            categories.get(category, 0) + amount
        )

    for category, amount in categories.items():
        print(f"{category}: {amount:,.2f}")


# Show all transactions
def show_transactions(data):
    print("\n====== INCOMES ======")

    for income in data["incomes"]:
        print(
            f"{income['source']}: "
            f"{income['amount']:,.2f}"
        )

    print("\n====== EXPENSES ======")

    for expense in data["expenses"]:
        print(
            f"{expense['category']}: "
            f"{expense['amount']:,.2f}"
        )


# Main program
def main():
    data = load_data()

    while True:
        print("\n==============================")
        print("       EXPENSE TRACKER")
        print("==============================")

        print("1. Add Expense")
        print("2. Add Income")
        print("3. Financial Report")
        print("4. Show Transactions")
        print("5. Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            add_expense(data)

        elif choice == "2":
            add_income(data)

        elif choice == "3":
            show_report(data)

        elif choice == "4":
            show_transactions(data)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()