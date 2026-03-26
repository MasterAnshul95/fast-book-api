from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.payroll_service import generate_payroll
from app.dependencies.auth_dependency import get_current_user
from app.schemas.payroll_schema import PayrollCreate,PayrollResponse

router = APIRouter(prefix="/api/v1/payroll",tags=["Payroll"])

@router.post("/",response_model=PayrollResponse)
def create_payroll_router(data:PayrollCreate,current_user=Depends(get_current_user),db:Session = Depends(get_db)):
    return generate_payroll(db,data.employee_id,data.month,data.year)