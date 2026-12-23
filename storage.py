from models import Expense
from dataclasses import asdict
import json

def load_expenses():
    try: 
        with open("expenses.json", "r", encoding="utf-8") as f:
            data = json.load(f)
            info = []
            for d in data:
                info.append(Expense(**d))
            return info
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    info = []
    for e in expenses:
        info.append(asdict(e))
    with open("expenses.json","w", encoding="utf-8") as f:
        json.dump(info ,f , indent =4)