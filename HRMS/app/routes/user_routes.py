from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.services import user_service
from app.core.database import get_db
from app.schemas.user_schema import UserResponse,CreateUser
from app.dependencies.auth_dependency import get_current_user
from app.models.user import User

router = APIRouter(prefix="/api/v1/users",tags=["Users"])

@router.post("/",response_model=UserResponse)
def create_user_router(user:CreateUser,db:Session = Depends(get_db)):
    return user_service.register_user(db,user)

@router.get("/me",response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return current_user