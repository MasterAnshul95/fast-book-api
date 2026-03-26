from sqlalchemy.orm import Session
from app.models.user_model import User
from fastapi import HTTPException

def create_user(db:Session,user):
    new_user = User(
        email=user.email,
        password=user.password,
        username = user.username
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

def get_user_by_email(db:Session,email):
    return db.query(User).filter(User.email==email).first()

def get_all_user(db:Session,skip: int = 0,limit:int=10):
    return db.query(User).offset(skip).limit(limit).all()

def admin_required(user):
    if user.role != "admin":
        raise HTTPException(status_code=403,detail="Permission required")
    return user