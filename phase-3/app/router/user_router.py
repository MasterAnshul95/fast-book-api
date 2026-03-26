from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from app.schema.user_schema import CreateUser,UserLogin,UserResponse
from app.services import auth_service
from app.core.database import get_db

router = APIRouter(prefix="/users",tags=["users"])

@router.get("/")
def get_current_user_profile(current_user = Depends(get_current_user)):
    return current_user

@router.get("/all",response_model=list[UserResponse])
def get_all_user_router(page:int = 1,limit:int = 10,db:Session = Depends(get_db)):
    skip = (page -1) * limit
    return auth_service.get_all_user(db,skip,limit)

@router.get("/admin")
def admin_route(admin = Depends(auth_service.get_admin_only_user)):
    return {"message":"Admin access granted "}
