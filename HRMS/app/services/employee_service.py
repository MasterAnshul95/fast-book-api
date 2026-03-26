from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.repository import employee_repo

def create_employee(db:Session,employee,current_user):
    emp_data = employee.dict()
    emp_data["created_by"] = current_user.id

    return employee_repo.create_employee(db,emp_data)

def get_all_employees(db:Session):
    return employee_repo.get_all_employees(db)