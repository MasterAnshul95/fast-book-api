from sqlalchemy.orm  import Session
from fastapi import HTTPException

from app.models.user import User
from app.repository import user_repo
from app.core.security import hash_password
from app.schemas.user_schema import CreateUser

def register_user(db:Session,user:CreateUser):
    existing_user = user_repo.get_user_by_email(db,user.email)

    if existing_user:
        raise HTTPException(status_code=400,detail="User already exist..")
    hashed = hash_password(user.password)

    new_user = user_repo.create_user(
        db,
        {"name":user.name,
         "email" : user.email,
         "password":hashed
         }
    )
    return new_user