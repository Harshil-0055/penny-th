import pandas as pd
import matplotlib.pyplot as plt

from datetime import date
from piggy import Piggy


# Available categories
CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")

# CSV file name
FILE_NAME = "expenses.csv"


# --------------------------------
# LOAD EXPENSES FROM CSV
# --------------------------------

def load_expenses():

    try:
        df = pd.read_csv(FILE_NAME)

        required_columns = ["amount", "category", "note", "date"]

        if not all(col in df.columns for col in required_columns):
            print("Invalid CSV format. Starting with empty expenses.")
            return []

        expenses = df[required_columns].to_dict("records")

        return expenses

    except FileNotFoundError:
        print("No previous expense file found.")
        return []

    except pd.errors.EmptyDataError:
        print("CSV file is empty.")
        return []

    except (ValueError, OSError) as e:
        print("Error loading expenses:", e)
        return []


# --------------------------------
# SAVE EXPENSES TO CSV
# --------------------------------

def save_expenses(expenses):

    try:
        df = pd.DataFrame(
            expenses,
            columns=["amount", "category", "note", "date"]
        )

        df.to_csv(FILE_NAME, index=False)

        print("Expenses saved successfully!")

    except (OSError, ValueError) as e:
        print("Error saving expenses:", e)


# --------------------------------
# ADD EXPENSE
# --------------------------------

def add_expense(expenses):

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than zero.")
            return

        print("Categories:", CATEGORIES)

        category = input("Enter category: ").strip().capitalize()

        if category not in CATEGORIES:
            print("Invalid category.")
            return

        note = input("Enter note: ").strip()

        today = date.today().isoformat()

        expense = {
            "amount": amount,
            "category": category,
            "note": note,
            "date": today
        }

        expenses.append(expense)

        print("Expense added successfully!")

        # Save after adding an expense
        save_expenses(expenses)

    except ValueError:
        print("Please enter a valid amount.")


# --------------------------------
# SHOW ALL EXPENSES
# --------------------------------

def show_expenses(expenses):

    if len(expenses) == 0:
        print("No expenses recorded yet.")
        return

    print("\n========== ALL EXPENSES ==========")

    for i, expense in enumerate(expenses, start=1):

        print("\nExpense", i)
        print("Amount   :", expense["amount"])
        print("Category :", expense["category"])
        print("Note     :", expense["note"])
        print("Date     :", expense["date"])


# --------------------------------
# CALCULATE SUMMARY
# --------------------------------

def show_summary(expenses, budget):

    total_spent = sum(float(e["amount"]) for e in expenses)

    money_left = budget - total_spent

    percentage = (total_spent / budget) * 100

    print("\n========== MONTHLY SUMMARY ==========")

    print("Monthly budget :", budget)
    print("Total spent    :", round(total_spent, 2))
    print("Money left     :", round(money_left, 2))
    print("Budget used    :", round(percentage, 2), "%")


# --------------------------------
# SHOW PIGGY'S MOOD
# --------------------------------

def show_mood(expenses, budget, piggy):

    total_spent = sum(float(e["amount"]) for e in expenses)

    percentage = (total_spent / budget) * 100

    mood, message = piggy.get_mood(percentage)

    print("\n========== PIGGY'S MOOD ==========")

    print("Piggy is", mood + ":", message)

    print("Budget used:", round(percentage, 2), "%")


# --------------------------------
# SHOW BADGES
# --------------------------------

def show_badges(expenses, budget, piggy):

    total_spent = sum(float(e["amount"]) for e in expenses)

    percentage = (total_spent / budget) * 100

    badges = piggy.get_badges(len(expenses), percentage)

    print("\n========== MY BADGES ==========")

    if len(badges) == 0:
        print("No badges earned yet.")

    else:
        print("Badges:")

        for badge in badges:
            print("-", badge)


# --------------------------------
# DRAW PIE CHART
# --------------------------------

def show_pie_chart(expenses):

    if len(expenses) == 0:
        print("No expenses available for chart.")
        return

    df = pd.DataFrame(expenses)

    # Group expenses by category
    category_total = df.groupby("category")["amount"].sum()

    print("\nGenerating pie chart...")

    category_total.plot(
        kind="pie",
        autopct="%1.1f%%",
        figsize=(7, 7)
    )

    plt.title("Monthly Expenses by Category")
    plt.ylabel("")

    plt.tight_layout()

    # Save chart
    plt.savefig("pie_chart.png")

    print("Pie chart saved as pie_chart.png")

    plt.show()
    plt.close()


# --------------------------------
# GET MONTHLY BUDGET
# --------------------------------

def get_budget():

    while True:

        try:
            budget = float(input("Enter monthly budget: "))

            if budget > 0:
                return budget

            else:
                print("Budget must be greater than zero.")

        except ValueError:
            print("Please enter a valid number.")


# --------------------------------
# MAIN FUNCTION
# --------------------------------

def main():

    print("===== SAVE THE PENNY =====")

    budget = get_budget()

    # Create Piggy object
    piggy = Piggy(budget)

    # Load previous expenses
    expenses = load_expenses()

    print("Loaded", len(expenses), "expenses.")

    # Main menu
    while True:

        print("\n===== SAVE THE PIGGY =====")

        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            add_expense(expenses)

        elif choice == "2":

            show_expenses(expenses)

        elif choice == "3":

            show_summary(expenses, budget)

        elif choice == "4":

            show_mood(expenses, budget, piggy)

        elif choice == "5":

            show_badges(expenses, budget, piggy)

        elif choice == "6":

            show_pie_chart(expenses)

        elif choice == "0":

            save_expenses(expenses)

            print("Thank you for using Save the Penny!")

            break

        else:

            print("Invalid choice. Please try again.")


# Run program
if __name__ == "__main__":
    main()