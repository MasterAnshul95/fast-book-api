from fastapi import HTTPException
from sqlalchemy.orm import Session
from datetime import datetime,date

from app.repository import attendance_repo

def check_in(db:Session,employee_id:int):
    today = date.today()

    existing = attendance_repo.get_attendance_by_employee_date(db,employee_id,today)
    if existing:
        raise HTTPException(status_code=404,detail="Already checked in today")
    return attendance_repo.create_attendance(
        db,
        {"employee_id":employee_id,
         "date":today,
         "check_in":datetime.utcnow()
         }
    )

def check_out(db:Session,employee_id:int):
    today = date.today()

    attendance = attendance_repo.get_attendance_by_employee_date(db,employee_id,today)
    if not attendance:
        raise HTTPException(status_code=404,detail="Attendance not for that day..")
    
    if attendance.check_out:
        raise HTTPException(status_code=400,detail="Already check out..")
    attendance.check_out = datetime.utcnow()
    return attendance_repo.update_checkout(db,attendance)