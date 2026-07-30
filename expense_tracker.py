import csv
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


def add_expense():
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense Added Successfully!\n")


def view_expenses():
    with open(FILE_NAME, "r") as file:
        reader = list(csv.reader(file))

        if len(reader) <= 1:
            print("No expenses found.\n")
            return

        print("\nExpense Records")
        print("-" * 70)
        print("No\tDate\t\tCategory\tAmount\tDescription")

        for i, row in enumerate(reader[1:], start=1):
            print(f"{i}\t{row[0]}\t{row[1]}\t\t{row[2]}\t{row[3]}")
        print()


def update_expense():
    with open(FILE_NAME, "r") as file:
        data = list(csv.reader(file))

    if len(data) <= 1:
        print("No expenses available.\n")
        return

    view_expenses()

    num = int(input("Enter Expense Number to Update: "))

    if num < 1 or num >= len(data):
        print("Invalid Number\n")
        return

    data[num][0] = input("New Date: ")
    data[num][1] = input("New Category: ")
    data[num][2] = input("New Amount: ")
    data[num][3] = input("New Description: ")

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

    print("Expense Updated Successfully!\n")


def delete_expense():
    with open(FILE_NAME, "r") as file:
        data = list(csv.reader(file))

    if len(data) <= 1:
        print("No expenses available.\n")
        return

    view_expenses()

    num = int(input("Enter Expense Number to Delete: "))

    if num < 1 or num >= len(data):
        print("Invalid Number\n")
        return

    data.pop(num)

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(data)

    print("Expense Deleted Successfully!\n")


def total_expense():
    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            total += float(row["Amount"])

    print("Total Expense =", total)
    print()


def monthly_expense():
    month = input("Enter Month (YYYY-MM): ")

    total = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Date"].startswith(month):
                total += float(row["Amount"])

    print("Monthly Expense =", total)
    print()


while True:
    print("===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Total Expense")
    print("6. Monthly Expense")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        update_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        total_expense()

    elif choice == "6":
        monthly_expense()

    elif choice == "7":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid Choice\n")