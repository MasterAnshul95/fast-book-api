from sqlalchemy import Column,String,Integer,ForeignKey
from app.core.database import Base

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer,primary_key=True,autoincrement=True)
    title = Column(String)
    amount = Column(Integer)
    category = Column(String)

    user_id = Column(Integer,ForeignKey("users.id"))

    