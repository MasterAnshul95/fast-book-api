from sqlalchemy import Column,String,Integer
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,autoincrement=True,primary_key=True,index=True)
    email = Column(String,unique=True,index=True)
    password = Column(String)
    username = Column(String)
    role = Column(String,default="user")

