expenses = []

def add_expense(name,category,amount):
    expenses.append({"name": name,"category": category, "amount": amount})

add_expense("Gluestick","Supplies",45)    
add_expense("Maggie","Food",25)  
add_expense("Apples","Grocery",95)  
add_expense("Pen","Supplies",15)  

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
    else: print("Choose a valid number")
        
def filter_by_category(category):
    found = []
    for e in expenses:
        if e["category"].lower() == category.lower():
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
    return total   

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
    status = int(input("Choose a valid number: "))
    if status in range(1,7):
        match status:
            case 1:
                while True:
                    choice = input("1. Add  2. Quit: ")
                    if choice == '1':
                        name = input("Expense Name: ")
                        category = input("Expense Category: ")
                        amount = int(input("expense Amount($): "))
                        add_expense(name,category,amount)
                    elif choice == '2':
                        break
            case 2:
                view_expenses()
            case 3:
                while True:
                    choice = input("1. Delete  2. Quit: ")  
                    if choice == '1':
                        view_expenses()
                        number = int(input("Add the expense number to delete: "))
                        delete_expense(number)
                    elif choice == "2":
                        break    
            case 4:
                while True:
                    choice = input("1. Filter 2. Quit: ") 
                    if choice == '1':
                        category = input("Eneter a category: ")
                        filter_by_category(category)
                    if choice == '2':
                        break
            case 5:
                print(total_spent())
            case 6:
                pass

    
