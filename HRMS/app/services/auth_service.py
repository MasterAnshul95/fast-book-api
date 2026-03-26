from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.core.security import hash_password,verify_password,create_access_token
from app.repository import user_repo

def login_user(db:Session,user):
    db_user = user_repo.get_user_by_email(db,user.email)

    if not db_user:
        raise HTTPException(status_code=404,detail="User not registered..")
    if not verify_password(user.password,db_user.password):
        raise HTTPException(status_code=404,detail="Incorrect password")
    token = create_access_token({"user_id":db_user.id})

    return {"token":token,"token_type":"Bearer"}