print("Expense Tracker Project Started")

import pandas as pd
import matplotlib.pyplot as plt
import csv
import os

file_name = "expenses.csv"

# Create CSV File Automatically
if not os.path.exists(file_name):
    with open(file_name, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])


# Add Expense
def add_expense():
    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    amount = float(input("Enter Amount: "))
    description = input("Enter Description: ")

    with open(file_name, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("Expense Added Successfully")


# View Expenses
def view_expenses():
    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Found")
    else:
        print(df)


# Delete Expense
def delete_expense():
    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Available")
        return

    print(df)

    index = int(input("Enter Row Index To Delete: "))

    if index in df.index:
        df = df.drop(index)
        df.to_csv(file_name, index=False)
        print("Expense Deleted Successfully")
    else:
        print("Invalid Index")


# Expense Summary
def expense_summary():
    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Available")
        return

    total = df["Amount"].sum()

    print("\n===== EXPENSE SUMMARY =====")
    print("Total Expense:", total)

    category_summary = df.groupby("Category")["Amount"].sum()

    print("\nCategory Wise Expense")
    print(category_summary)

    highest = category_summary.idxmax()

    print("\nHighest Expense Category:", highest)


# Bar Chart
def show_bar_chart():
    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Available")
        return

    category_summary = df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(8, 5))
    category_summary.plot(kind="bar")

    plt.title("Category Wise Expenses")
    plt.xlabel("Category")
    plt.ylabel("Amount")

    plt.tight_layout()
    plt.show()


# Pie Chart
def show_pie_chart():
    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Available")
        return

    category_summary = df.groupby("Category")["Amount"].sum()

    plt.figure(figsize=(7, 7))

    category_summary.plot(
        kind="pie",
        autopct="%1.1f%%"
    )

    plt.title("Expense Distribution")
    plt.ylabel("")

    plt.show()


# Monthly Analysis
def monthly_analysis():

    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Available")
        return

    df["Date"] = pd.to_datetime(df["Date"])

    monthly = df.groupby(
        df["Date"].dt.month_name()
    )["Amount"].sum()

    print("\n===== MONTHLY EXPENSE =====")
    print(monthly)

    monthly.plot(
        kind="bar",
        figsize=(8, 5)
    )

    plt.title("Monthly Expense Analysis")
    plt.xlabel("Month")
    plt.ylabel("Amount")

    plt.tight_layout()
    plt.show()


# Export Report
def export_report():

    df = pd.read_csv(file_name)

    if df.empty:
        print("No Expenses Available")
        return

    summary = df.groupby(
        "Category"
    )["Amount"].sum()

    summary.to_csv(
        "expense_summary_report.csv"
    )

    print("Report Exported Successfully")
    print("File Name : expense_summary_report.csv")


# Main Menu
while True:

    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Delete Expense")
    print("4. Expense Summary")
    print("5. Bar Chart")
    print("6. Pie Chart")
    print("7. Monthly Analysis")
    print("8. Export Report")
    print("9. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        delete_expense()

    elif choice == "4":
        expense_summary()

    elif choice == "5":
        show_bar_chart()

    elif choice == "6":
        show_pie_chart()

    elif choice == "7":
        monthly_analysis()

    elif choice == "8":
        export_report()

    elif choice == "9":
        print("Thank You")
        break

    else:
        print("Invalid Choice")