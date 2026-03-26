from sqlalchemy.orm import Session
from app.models.employee import Employee
from sqlalchemy import or_

def create_employee(db:Session,data:dict):
    employee = Employee(**data)
    db.add(employee)
    db.commit()
    db.refresh(employee)

    return employee

def get_all_employees(db:Session,skip:int,limit:int,department:str = None,min_salary:int = None,max_salary:int=None,search:str = None):
    query = db.query(Employee)

    if department:
        query = query.filter(Employee.department == department)
    
    if min_salary:
        query = query.filter(Employee.min_salary == min_salary)

    if max_salary:
        query = query.filter(Employee.max_salary == max_salary)
    
    if search:
        query = query.filter(or_(
            Employee.name.ilike(f"%{search}%"),
            Employee.email.ilike(f"%{search}%"),
        ))
    return query.offset(skip).limit(limit).all()

def get_total_count(db:Session):
    return db.query(Employee).count()