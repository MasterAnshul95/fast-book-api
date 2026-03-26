from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.services import auth_service
from app.core.database import get_db
from app.schemas.user_schema import LoginRequest

router = APIRouter(prefix="/api/v1/auth",tags=["Auth"])

@router.post("/login")
def login(user:LoginRequest,db:Session = Depends(get_db)):
    return auth_service.login_user(db,user)