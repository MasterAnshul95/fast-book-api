from sqlalchemy import Column,Integer,String,ForeignKey
from app.core.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer,primary_key=True,index=True,autoincrement=True)
    name = Column(String)
    email = Column(String,unique=True,nullable=False)
    department = Column(String,nullable=False)
    salary = Column(Integer)

    created_by = Column(Integer,ForeignKey("users.id"))