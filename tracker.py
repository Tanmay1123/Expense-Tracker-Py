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

def delete_expense():
    view_expenses()
    num = int(input("Enter Expense No. to delete that expense: "))
    if 1<= num <= len(expenses):
        expenses.pop(num-1)
    else: print("Choose a valid number")
        
      


delete_expense()
    
