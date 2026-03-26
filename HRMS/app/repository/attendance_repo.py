from sqlalchemy.orm import Session
from app.models.attendance import Attendance
from datetime import date

def create_attendance(db:Session,data:dict):
    new_attendance = Attendance(**data)
    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)
    return new_attendance

def update_checkout(db:Session,attendance):
    db.commit()
    db.refresh(attendance)
    return attendance

def get_attendance_by_employee_date(db:Session,emp_id:int,today:date):
    return db.query(Attendance).filter(Attendance.employee_id == emp_id,Attendance.date == today).first()

