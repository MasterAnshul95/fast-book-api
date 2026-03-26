from fastapi import APIRouter,Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.schema.user_schema import UserCreate
from app.core.database import get_db
from app.services import user_service
from fastapi import BackgroundTasks
from slowapi.decorator import limiter
from fastapi import UploadFile,File
import shutil

router = APIRouter(prefix="/api/v1/users",tags=["users"])

@router.post("/")
async def create_user_router(data:UserCreate,db:AsyncSession = Depends(get_db)):
    return await user_service.create_user(db,data)

@router.get("/user")
@limiter.limit("5/minute")
async def get_users_router(request:Request,db:AsyncSession = Depends(get_db)):
    return await user_service.get_users(db)

@router.post("/register")
def register_user(background_tasks:BackgroundTasks):
    background_tasks.add_task(user_service.send_email)
    return {"message":"user registered successfully.."}

@router.post("/upload")
async def upload_file(file:UploadFile = File(...)):
    file_path = f"uploads/{file.filename}"

    with open(file_path,"wb") as buffer:
        shutil.copyfileobj(file.file,buffer)

    return {
        "filename": file.filename,
        "message":"uploaded succesully"
    }