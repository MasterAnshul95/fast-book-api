from pydantic import BaseModel
from app.models.expense_model import Expense

class ExpenseCreate(BaseModel):
    title:str
    amount:int
    category:str

class ExpenseResponse(ExpenseCreate):
    id:int

    class Config():
        from_attributes = True