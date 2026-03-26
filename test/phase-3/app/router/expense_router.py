from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.services.auth_service import get_current_user
from app.core.database import get_db
from app.schema.expense_schema import ExpenseCreate,ExpenseResponse
from app.repository import expense_repository

router = APIRouter(prefix="/api/v1/expense",tags=["Expenses"])

@router.post("/",response_model=ExpenseResponse)
def create_expense_router(data:ExpenseCreate,db:Session = Depends(get_db),user = Depends(get_current_user)):
    return expense_repository.create_expense(db,data)

@router.get("/all",response_model=list[ExpenseResponse])
def get_all(db:Session = Depends(get_db),user = Depends(get_current_user)):
    return expense_repository.get_all_expenses(db,user.id)

@router.get("/{id}",response_model=ExpenseResponse)
def get_by_id(id:int,db:Session = Depends(get_db)):
    return expense_repository.get_expense_by_id(db,id)

@router.put("/{id}",response_model=ExpenseResponse)
def update_expense_router(id:int,data:ExpenseCreate,db:Session = Depends(get_db)):
    return expense_repository.update_expense(db,id,data)

@router.delete("/{id}",response_model=ExpenseResponse)
def delete_expense_router(id:int,db:Session = Depends(get_db)):
    return expense_repository.delete_expense(db,id)

@router.post("/ex")
def create_expense(data,db:Session = Depends(get_db),user = Depends(get_current_user)):
    return expense_repository.create_expense(db,data,user.id)

