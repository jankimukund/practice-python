import json
import os
FILE_NAME="expense.json"

def read_file_expenses():
    try:
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME,"r") as file:
                expenses=json.load(file)
                return expenses
        else:
            return []
    except Exception as e:
        print(f"Error reading file: {e}")
        return []

def create_file_expenses(expenses):
    with open(FILE_NAME,"w")as file:
        json.dump(expenses,file,indent=4)

def add_expenses(expenses):
    try:
        amount=float(input("Enter the amount:"))
        if amount<=0:
            print("Amount should be greater than 0")
            return
    except ValueError:
            print("Invalid input.Please enter a valid amount")
            return

    category=input("Enter the category(food/travel/bills/other):")
    description=input("Enter the description:")
    new_id=max([item["id"] for item in expenses])+1 if expenses else 1

    Expense_dictionary={
        "id":new_id,
        "amount":amount,
        "category":category,
        "description":description
        }

    expenses.append(Expense_dictionary) 
    create_file_expenses(expenses)
    print("Expense added successfully")
        
def view_expenses(expenses):
    if not expenses:
        print("No expenses found")
        return
    for item in expenses:
        print(f"ID:{item['id']}|Amount:{item['amount']}|Category:{item['category']}|Description:{item['description']}")    
    total=sum([item["amount"] for item in expenses])
    print(f"--------------------------------------------")
    print(f"Total Expenses:{total}")

def category_wise_summary(expenses):
    if not expenses:
        print("No expenses found")
        return

    category_summary={}
    for item in expenses:
        category=item["category"]
        amount=item["amount"]
        if category not in category_summary:
            category_summary[category]=0
        category_summary[category]+=amount

    print("\nCategory wise summary:")
    for category,amount in category_summary.items():
        print(f"{category}:{amount}")

def delete_expense(expenses):
    if not expenses:
        print("No expenses found")
        return
    view_expenses(expenses)
    try:
        target_id = int(input("Enter the ID of the expense to delete:"))
    except ValueError:
        print("Invalid input.Please enter a valid ID")
        return

    initial_length = len(expenses)
    updated_expenses = [item for item in expenses if item["id"] != target_id]
    if len(updated_expenses) < initial_length:
        expenses[:] = updated_expenses
        create_file_expenses(expenses)
        print(f"Id {target_id} deleted successfully")
    else:
        print("No expense found with this id")
def main():
    expenses=read_file_expenses()
    while True:
        print("\nExpense Tracker")
        print("1.Add Expense")
        print("2.View Expenses")
        print("3.Category Wise Summary")
        print("4.Delete Expense")
        print("5.Exit")

        choice=input("Enter your choice:")
        if choice=="1":
            add_expenses(expenses)
        elif choice=="2":
            view_expenses(expenses)
        elif choice=="3":
            category_wise_summary(expenses)
        elif choice=="4":
            delete_expense(expenses)
        elif choice=="5":
            print("Thank you for using Expense Tracker")
            break
        else:
            print("Invalid choice.Please enter a valid choice")
if __name__=="__main__":
    main()    

        


            
