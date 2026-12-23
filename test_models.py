from models import Expense, add_expense, total_spent

def test_add_expense():
    info = []
    add_expense(info,"Burger","Food",2.99)
    assert len(info) == 1
    assert info[0].name == "Burger"

def test_total_spent():
    info = []
    add_expense(info,"Burger","Food",2.99)
    add_expense(info,"Scissors","Supplies",12.99)
    assert total_spent(info) == 15.98
