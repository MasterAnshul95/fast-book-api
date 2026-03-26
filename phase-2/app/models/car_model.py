from sqlalchemy import Column,Boolean,String,Integer
from app.core.database import Base

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer,autoincrement=True,primary_key=True)
    name = Column(String)
    price = Column(Integer)
    active = Column(Boolean)
    hp = Column(Integer)