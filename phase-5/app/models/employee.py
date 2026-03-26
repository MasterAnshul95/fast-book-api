from sqlalchemy import Column,Integer,String,Boolean,DateTime
from app.core.database import Base
from datetime import datetime

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer,primary_key=True,index=True)
    name = Column(String)
    email = Column(String,unique=True)
    department = Column(String)
    salary = Column(Integer)
    is_active = Column(Boolean,default=True)
    created_at = Column(DateTime,default=datetime.utcnow)
