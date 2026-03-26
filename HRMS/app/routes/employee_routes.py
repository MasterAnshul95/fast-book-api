from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services import employee_service
from app.schemas.employee_schema import EmployeeCreate,EmployeeResponse
from app.dependencies.auth_dependency import get_current_user

router = APIRouter(prefix="/api/v1/employee",tags=["employee"])

@router.post("/",response_model=EmployeeResponse)
def create_employee(employee:EmployeeCreate,current_user = Depends(get_current_user),db:Session = Depends(get_db)):
    return employee_service.create_employee(db,employee,current_user)

@router.get("/all",response_model=list[EmployeeResponse])
def get_all_employees(current_user = Depends (get_current_user),db:Session = Depends(get_db)):
    return employee_service.get_all_employees(db)