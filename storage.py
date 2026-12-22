import json

def load_expenses():
    try: 
        with open("expenses.json", "r", encoding="utf-8") as f:
            data = json.load(f)
        return data
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open("expenses.json","w", encoding="utf-8") as f:
        json.dump(expenses, f, indent =4)