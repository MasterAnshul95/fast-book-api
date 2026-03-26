from sqlalchemy import Column,Integer,String,Date,DateTime,ForeignKey
from datetime import datetime
from app.core.database import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer,primary_key=True,index=True)
    employee_id = Column(Integer,ForeignKey("employees.id"),nullable=False)
    date = Column(Date,nullable=False)
    check_in = Column(DateTime,default=datetime.utcnow)
    check_out = Column(DateTime,nullable=True)

    