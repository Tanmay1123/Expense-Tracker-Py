import json
import os
import math

def is_file():
    if not os.path.exists("expenses.json"):
        with open("expenses.json", "w", encoding="utf-8") as f:
            json.dump([], f)

is_file()

def load_expenses():
    try: 
        with open("expenses.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except json.JSONDecodeError:
        print("Could not read expenses.json, resetting list.")
        return []

def save_expenses():
    with open("expenses.json","w", encoding="utf-8") as f:
        json.dump(expenses, f, indent =4)

expenses = load_expenses()

def add_expense(name,category,amount):
    expenses.append({"name": name,"category": category, "amount": amount})
    save_expenses()

def view_expenses():
    print(f'\n{"-"*15} Your Expenses {"-"*15}\n')
    if not expenses:
        print("No expenses added yet.\n")
    for num, e in enumerate(expenses, start=1):
        print(f'\n[ Expense No.{num} ]\n')
        print(f'Name: {e["name"]}')
        print(f'Category: {e["category"]}')
        print(f'Amount : ${e["amount"]}')    

def delete_expense(number):
    if 1<= number <= len(expenses):
        expenses.pop(number-1)
        print(f"Expense number {number} deleted!")
        save_expenses()
        return True
    else:
        print("Choose a valid number")
        return False
    
def filter_by_category(category):
    found = []
    for e in expenses:
        if e["category"].lower().strip() == category.lower().strip():
            found.append(e)
    if not found:
        print("Category not found")    
    
    for num, f in enumerate(found, start=1):
        print(f'\n[ Expense No.{num} ]\n')
        print(f'Name: {f["name"]}')
        print(f'Amount : ${f["amount"]}')        

def total_spent():
    total = 0
    for e in expenses:
        total += e["amount"]
    return round(total ,2)   

status = 0
while status != 6:
    print('''
----------- EXPENSE HUB -----------  

        1. Add expenses
        2. View expenses
        3. Delete expenses
        4. Filter expense by category
        5. Total spent
        6. Exit  
''')
    try:
        status = int(input("Choose a valid number: "))
    except ValueError:
        print("Enter a valid integer (1 to 6)")
        continue
    if status in range(1,7):
        match status:
            case 1:
                while True:
                    choice = input("1. Add  2. Quit: ").strip()
                    if choice == '1':
                        while True:    
                            name = input("Expense Name: ").strip()
                            if name:
                                break
                            print("Cannot be empty")
                        while True:
                            category = input("Expense Category: ").strip()
                            if category:
                                break
                            print("Cannot be empty")
                        while True:
                            try:
                                amount = round(float(input("Expense Amount($): ")), 2)
                            except ValueError:
                                print("Please enter a valid amount!")
                                continue
                            if not (math.isfinite(amount) and amount > 0):
                                print("Enter a positive finite number.")
                            else:
                                add_expense(name,category,amount)
                                break
                    elif choice == '2':
                        break
            case 2:
                view_expenses()
            case 3:
                while True:
                    choice = input("1. Delete  2. Quit: ").strip()  
                    if choice == '1':
                        view_expenses()
                        if not expenses:
                            continue
                        while True:
                            try:
                                number = int(input("Enter the expense number to delete (0 to cancel): "))
                            except ValueError:
                                print("Digits Only!")     
                                continue
                            if number == 0:
                                break
                            elif delete_expense(number):
                                break
                    elif choice == "2":
                        break    
            case 4:
                while True:
                    choice = input("1. Filter 2. Quit: ").strip() 
                    if choice == '1':
                        category = input("Enter a category: ")
                        filter_by_category(category)
                    elif choice == '2':
                        break
            case 5:
                print(total_spent())
            case 6:
                pass
              