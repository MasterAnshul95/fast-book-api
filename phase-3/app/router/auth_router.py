from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.schema.user_schema import CreateUser,UserLogin,UserResponse
from app.services import auth_service
from app.core.database import get_db

router = APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/",response_model=UserResponse)
def register_user(data:CreateUser,db:Session = Depends(get_db)):
    return auth_service.register_user(db,data)

@router.post("/login")
def login_user(data:UserLogin,db:Session = Depends(get_db)):
    return auth_service.login_user(db,data)

