from sqlalchemy.orm import Session
from app.models.payroll import Payroll

def create_payroll(db:Session,data:dict):
    payroll = Payroll(**data)
    db.add(payroll)
    db.commit()
    db.refresh(payroll)

    return payroll