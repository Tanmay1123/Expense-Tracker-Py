from models import Expense, add_expense, total_spent, delete_expense, filter_by_category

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

def test_delete_valid():
    info = []
    add_expense(info,"Burger","Food",2.99)
    add_expense(info,"Scissors","Supplies",12.99)
    assertion = delete_expense(info,1)
    assert assertion == True
    assert len(info) == 1
    assert info[0].name == "Scissors"

def test_delete_invalid():
    info = []
    add_expense(info,"Burger","Food",2.99)
    assertion = delete_expense(info,2)
    assert assertion == False
    assert len(info) == 1

def test_filter_by_category():
    info = []
    add_expense(info,"Burger","Food",2.99)
    add_expense(info,"Large Pizza","Food",6.99)
    add_expense(info,"Scissors","Supplies",12.99)
    found = filter_by_category(info,"food")
    assert len(found) == 2
    assert found[0].name == "Burger"
    assert found[1].name == "Large Pizza"

def test_total_empty():
    info = []
    assert total_spent(info) == 0    



