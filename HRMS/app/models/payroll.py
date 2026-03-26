from sqlalchemy import Column,String,Integer,ForeignKey
from app.core.database import Base

class Payroll(Base):
    __tablename__ = "payroll"

    id = Column(Integer,index=True,primary_key=True)
    employee_id = Column(Integer,ForeignKey("employees.id"))
    month = Column(Integer)
    year = Column(Integer)
    base_salary = Column(Integer)
    days_present = Column(Integer)
    total_days = Column(Integer)
    final_salary = Column(Integer)

    