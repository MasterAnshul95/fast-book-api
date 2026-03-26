from sqlalchemy.orm import Session
from app.models.expense_model import Expense

# create expense
def create_expense(db:Session,data):
    expense = Expense(**data.dict())
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

# get all expenses
def get_all_expenses(db:Session):
    return db.query(Expense).all()

# get expense by id 
def get_expense_by_id(db:Session,id:int):
    return db.query(Expense).filter(Expense.id == id).first()

# update expense
def update_expense(db:Session,id:int,data):
    update = db.query(Expense).filter(Expense.id == id).first()
    if not update:
        return None
    for key,value in data.dict().items():
        setattr(update,key,value)
    db.commit()
    db.refresh(update)
    return update
    
# delete expense 
def delete_expense(db:Session,id:int):
    deleted = db.query(Expense).filter(Expense.id == id).first()
    if not deleted:
        return None
    db.delete(deleted)
    db.commit()
    return deleted
