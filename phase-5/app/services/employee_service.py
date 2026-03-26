from sqlalchemy.orm import Session
from app.repository import employee_repo

def create_employee(db:Session,data):
    return employee_repo.create_employee(db,data.dict())

def get_employess(db:Session,page:int,page_size:int,department:str = None,min_salary:int = None,max_salary:int=None,search:str = None):
    skip = (page - 1) * page_size
    data = employee_repo.get_all_employees(db,skip,page_size,department,min_salary,max_salary,search)
    total = employee_repo.get_total_count(db)

    return {
        "total":total,
        "page":page,
        "page_size":page_size,
        "data":data
    }

def get_employess_count(db:Session):
    return employee_repo.get_total_count(db)