from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services import attendance_service
from app.dependencies.auth_dependency import get_current_user
from app.schemas.attendance_schema import AttendanceResponse

router = APIRouter(prefix="/api/v1/attendance",tags=["attendance"])

@router.post("/check-in",response_model=AttendanceResponse)
def check_in(
    employee_id:int,
    db:Session = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return attendance_service.check_in(db,employee_id)

@router.post("/check-out",response_model=AttendanceResponse)
def check_out(employee_id:int,db:Session=Depends(get_db),current_user = Depends(get_current_user)):
    return attendance_service.check_out(db,employee_id)