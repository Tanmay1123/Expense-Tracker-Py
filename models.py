from dataclasses import dataclass

@dataclass
class Expense:
    name: str
    category: str
    amount: float

    def __post_init__(self):
        self.amount = round(self.amount, 2)



def add_expense(expenses,name,category,amount):
    e = Expense(name,category,amount)
    expenses.append(e)
    

def delete_expense(expenses,number):
    if 1<= number <= len(expenses):
        expenses.pop(number-1)
        return True
    else:
        return False
    
def filter_by_category(expenses,category):
    found = []
    for e in expenses:
        if e.category.lower().strip() == category.lower().strip():
            found.append(e)    
    return found       

def total_spent(expenses):
    total = 0
    for e in expenses:
        total += e.amount
    return round(total ,2)      
