from app.models.expense_model import Expense
from fastapi import HTTPException

expenses = []
next_id = 1

def create_expense(data):
    global next_id
    expense = Expense(
        id= next_id,
        title = data.title,
        amount = data.amount,
        category = data.category
    )
    expenses.append(expense)
    next_id += 1
    return expense

def get_expenses():
    return expenses

def get_expense_by_id(id:int):
    for exp in expenses:
        if exp.id == id:
            return exp
    raise HTTPException(status_code=404,detail="Expense not found..")

def update_expense(id:int,data:Expense):
    for i,exp in enumerate(expenses):
        if exp.id == id:
            update = Expense(
                id = id,
                title = data.title,
                amount = data.amount,
                category = data.category
            )
            expenses[i] = update
            return update
    raise HTTPException(status_code=404,detail="Expense not found")

def delete_expense(id:int):
    for i,exp in enumerate(expenses):
        if exp.id == id:
            return expenses.pop(i)
        
    raise HTTPException(status_code=404,detail="Expense is not present")