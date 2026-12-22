import models as m
import storage as s
import math
import json

def view_expenses(expenses):
    print(f'\n{"-"*15} Your Expenses {"-"*15}\n')
    if not expenses:
        print("No expenses added yet.\n")
    for num, e in enumerate(expenses, start=1):
        print(f'\n[ Expense No.{num} ]\n')
        print(f'Name: {e["name"]}')
        print(f'Category: {e["category"]}')
        print(f'Amount : ${e["amount"]}')  

def main():
    try:
        expenses =s.load_expenses()
    except json.JSONDecodeError:
        print("File is corrupted!")
        return 
    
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
                                    m.add_expense(expenses,name,category,amount)
                                    s.save_expenses(expenses)
                                    break
                        elif choice == '2':
                            break
                case 2:
                    view_expenses(expenses)
                case 3:
                    while True:
                        choice = input("1. Delete  2. Quit: ").strip()  
                        if choice == '1':
                            view_expenses(expenses)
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
                                elif m.delete_expense(expenses,number):
                                    s.save_expenses(expenses)
                                    print("Expense Deleted!")
                                    break
                                else:
                                    print("Enter a valid number!")
                        elif choice == "2":
                            break    
                case 4:
                    while True:
                        choice = input("1. Filter 2. Quit: ").strip() 
                        if choice == '1':
                            category = input("Enter a category: ")
                            found = m.filter_by_category(expenses,category)
                            if found:
                                view_expenses(found)
                            else:
                                print("Nothing matched the category")    
                        elif choice == '2':
                            break
                case 5:
                    print(m.total_spent(expenses))
                case 6:
                    pass

if __name__ == "__main__":
    main()                      