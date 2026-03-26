from sqlalchemy import Column,String,Integer
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,autoincrement=True,index=True)
    username = Column(String)
    email = Column(String)
    password = Column(String,unique= True)