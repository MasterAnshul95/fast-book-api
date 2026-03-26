from sqlalchemy import Column,Integer,Boolean,String
from app.core.database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer,autoincrement=True,primary_key=True)
    name = Column(String)
    price = Column(Integer)
    author = Column(String)
    active = Column(Boolean)