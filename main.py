# Smart Expense Analyzer (Rule-Based) :--

from datetime import datetime

expenses = []

def add_expense() :
    name = input("Enter expense name: ")
    amount = float(input("Enter the amount: "))
    category = input("Enter expense category (Food/Travel/Study/Misc): ")
    description = input("Enter expense description: ")

    date_time = datetime.now().strftime("%Y-%m-%D %H:%M")

    expense = {
        "name" : name, 
        "amount" : amount,
        "category" : category,
        "description" : description,
        "date" : date_time
    }

    expenses.append(expense)
    print("Expense added successfully.")
    

def show_menu() :
    print("1. Add Expense")
    print("2. View Summary")
    print("3. View Insights")
    print("4. Exit")


def view_summary() :
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    total_expense = 0
    category_total = {}

    for expense in expenses :
        total_expense += expense["amount"]

        category = expense["category"]
        if category in category_total :
            category_total[category] += expense["amount"]
        else :
            category_total[category] = expense["amount"]

    print("\n-----Expense Summary-----\n")
    print(f"Total Expense : Rs. {total_expense}")

    print("\nCategory-Wise Expense: \n")
    for category, amount in category_total.items() :
        print(f"{category} : Rs. {amount}")

    print()
        

def view_insights() :
    if not expenses :
        print("No expenses recorded yet.\n")
        return
    
    total_expenses = 0
    category_total = {}

    for expense in  expenses :
        total_expenses += expense["amount"]
        category = expense["category"]

        if category in category_total :
            category_total[category] += expense["amount"]
        else :
            category_total[category] = expense["amount"]

    print("\n-----Expense Insights-----\n")

    for category, amount in category_total.items() :
        percentage = (amount / total_expenses) * 100

        if category.lower() == "food" and percentage > 40 :
            print(f"⚠️ High food spending ({percentage:.1f}%)")

        elif category.lower() == "travel" and percentage > 30 :
            print(f"⚠️ Travel expenses are high ({percentage:.1f}%)")

        elif category.lower() == "study" and percentage < 10 :
            print(f"📉 Low investment in Study ({percentage:.1f}%)")

        else :
            print(f"ℹ️ {category} spending is normal ({percentage:.1f}%)")

    print()
    
            


while True :
    show_menu()
    choice = int(input("Choose an input: "))

    if (choice == 1) :
        add_expense()
    elif (choice == 2) :
        view_summary()
    elif (choice == 3) :
        view_insights()
    elif (choice == 4) :
        print("Exiting the program...")
        break
    else :
        print("Invalid choice. Try again! \n")
