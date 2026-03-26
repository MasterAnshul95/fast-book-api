from sqlalchemy.orm import Session
from datetime import date
import calendar

from app.repository import payroll_repo
from app.models.attendance import Attendance
from app.models.employee import Employee

def generate_payroll(db:Session,employee_id:int,month:int,year:int):
    # get employee
    employee = db.query(Employee).filter(Employee.id == employee_id).first()
    if not employee:
        raise Exception("Not found")
    # total days
    total_days = calendar.monthrange(year,month)[1]
    # count present days
    present_days = db.query(Attendance).filter(Attendance.employee_id == employee_id,
                                               Attendance.date >= date(year,month,1),
                                               Attendance.date <= date(year,month,total_days)).count()
    
    # salary calculation
    base_salary = employee.salary
    final_salary = int((present_days/total_days)*base_salary)

    # save payroll
    return payroll_repo.create_payroll(db,{
        "employee_id":employee_id,
        "month":month,
        "year":year,
        "base_salary":base_salary,
        "days_present":present_days,
        "total_days":total_days,
        "final_salary":final_salary
    })

    