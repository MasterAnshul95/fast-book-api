from fastapi import HTTPException,Depends
from app.core.database import get_db
from app.core.security import oauth2_scheme,decode_token
from sqlalchemy.orm import Session
from app.repository import user_repository

from app.core.security import create_access_token,verify_password,hash_password
from app.repository import user_repository

def register_user(db:Session,data):
    existing = user_repository.get_user_by_email(db,data.email)
    if existing:
        raise HTTPException(status_code=404,detail="user already present")
    data.password = hash_password(data.password)
    user = user_repository.create_user(db,data)
    return user

def login_user(db:Session,data):
    user = user_repository.get_user_by_email(db,data.email)
    if not user:
        raise HTTPException(status_code=404,detail="user not found..")
    if not verify_password(data.password,user.password):
        raise HTTPException(status_code=404,detail="password incorrect..")
    token = create_access_token({"user_id":user.id})

    return token

def get_current_user(token:str = Depends(oauth2_scheme),db:Session = Depends(get_db)):
    payload = decode_token(token)
    user_id = payload("user_id")

    if not user_id:
        raise HTTPException(status_code=404,detail="user not found..")
    
    user = db.query(user_repository.User).filter(user_repository.User.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404,detail="User not found..")
    return user

# get all users
def get_all_user(db:Session,skip,limit):
    return user_repository.get_all_user(db,skip,limit)

# admin only user

def get_admin_only_user(user = Depends(get_current_user)):
    return user_repository.admin_required(user)