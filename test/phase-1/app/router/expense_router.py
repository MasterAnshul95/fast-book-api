from fastapi import APIRouter
from app.services import expense_service
from app.models.expense_model import Expense

router = APIRouter(prefix="/api/v1/expense",tags=["Expense"])

@router.post("/")
def create_expense_router(data:Expense):
    return expense_service.create_expense(data)

@router.get("/all")
def get_all_expenses_router():
    return expense_service.get_expenses()

@router.get("/{id}")
def get_expense_by_id_router(id:int):
    return expense_service.get_expense_by_id(id)

@router.put("/id")
def update_expense_router(id:int,data:Expense):
    return expense_service.update_expense(id,data)

@router.delete("/{id}")
def delete_expense_router(id:int):
    return expense_service.delete_expense(id)