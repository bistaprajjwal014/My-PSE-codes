# Expense Tracker

expenses = {
    "Food": [],
    "Utilities": [],
    "Entertainment": [],
    "Transportation": [],
    "Healthcare": []
}



def add_expense():

    print("Available categories:")
    for category in expenses:
        print(category)

    category = input("Enter category: ").capitalize()

    if category in expenses:
        amount = float(input("Enter expense amount: "))

        expenses[category].append(amount)

        print("Expense added successfully!")

    else:
        print("Invalid category!")



def total_expense():

    category = input("Enter category: ").capitalize()

    if category in expenses:
        total = sum(expenses[category])
        print("Total expense:", total)

    else:
        print("Invalid category!")



def average_expense():

    category = input("Enter category: ").capitalize()

    if category in expenses:

        if len(expenses[category]) > 0:

            average = sum(expenses[category]) / len(expenses[category])

            print("Average expense:", average)

        else:
            print("No expenses recorded!")

    else:
        print("Invalid category!")



def main():

    while True:

        print("\n===== EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. Total Expense")
        print("3. Average Expense")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            total_expense()

        elif choice == "3":
            average_expense()

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")


main()