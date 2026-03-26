from sqlalchemy.orm import Session
from app.models.expense_model import Expense
from app.core.security import hash_password,verify_password,create_access_token
from app.models.user_model import User
from fastapi import HTTPException

# create expense
def create_expense(db:Session,data,user_id):
    expense = Expense(**data.dict(),user_id=user_id)
    db.add(expense)
    db.commit()
    db.refresh(expense)
    return expense

# get all expenses
def get_all_expenses(db:Session,user_id:int):
    return db.query(Expense).filter(Expense.user_id == user_id).all()

# get expense by id 
def get_expense_by_id(db:Session,id:int,user_id: int):
    expense = db.query(Expense).filter(Expense.id == id,Expense.user_id == user_id).first()
    if not expense:
        raise HTTPException(status_code=404,detail="status not found..") 
    return  expense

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

#  register user
def register_user(db:Session,data):
    hashed = hash_password(data.password)
    user = User(
        email = data.email,
        password = hashed
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def login_user(db:Session,data):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404,detail="user not found..")
    if not verify_password(data.password,user.password):
        raise HTTPException(status_code=404,detail="incorrect password..")
    token = create_access_token({"user_id":user.id})
    return {"token":token}
