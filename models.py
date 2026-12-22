def add_expense(expenses,name,category,amount):
    expenses.append({"name": name,"category": category, "amount": amount})
    

def delete_expense(expenses,number):
    if 1<= number <= len(expenses):
        expenses.pop(number-1)
        return True
    else:
        return False
    
def filter_by_category(expenses,category):
    found = []
    for e in expenses:
        if e["category"].lower().strip() == category.lower().strip():
            found.append(e)    
    return found       

def total_spent(expenses):
    total = 0
    for e in expenses:
        total += e["amount"]
    return round(total ,2)      