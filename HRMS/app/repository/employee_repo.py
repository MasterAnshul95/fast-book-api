from sqlalchemy.orm import Session
from app.models.employee import Employee

def create_employee(db:Session,data:dict):
    new_employee = Employee(**data)
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee

def get_all_employees(db:Session):
    return db.query(Employee).all()