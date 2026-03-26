from sqlalchemy import Column,String,Integer
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,autoincrement=True,index=True)
    name = Column(String,nullable=False)
    email = Column(String,unique=True,nullable=False,index=True)
    password = Column(String,nullable=False)
    role = Column(String,default="hr")