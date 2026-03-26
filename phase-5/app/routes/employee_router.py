from fastapi import APIRouter,Depends,Query
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schema.employee_schema import EmployeeCreate,EmployeeResponse,PaginatedEmployeeResponse
from app.services import employee_service

router = APIRouter(prefix="/api/v1/employess",tags=["Employees"])

@router.post("/",response_model=EmployeeResponse)
def create_employee_router(employee:EmployeeCreate,db:Session = Depends(get_db)):
    return employee_service.create_employee(db,employee)

@router.get("/",response_model=PaginatedEmployeeResponse)
def get_employees(page:int = Query(1,gt=1),page_size:int = Query(10,le=100),department:str = None,min_salary:int = None,max_salary:int=None,search:str = None,db:Session=Depends(get_db)):
    return employee_service.get_employess(db,page,page_size,department,min_salary,max_salary,search)