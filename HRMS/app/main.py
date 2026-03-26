from fastapi import FastAPI
from app.core.database import Base,engine
from app.models import user,employee,attendance,payroll
from app.routes.user_routes import router as user_router
from app.routes.auth_routes import router as auth_router
from app.routes.employee_routes import router as employee_router
from app.routes.attendance_routers import router as attendance_router
from app.routes.payroll_routes import router as payroll_router

app = FastAPI()

Base.metadata.create_all(bind = engine)

app.include_router(user_router)
app.include_router(auth_router)
app.include_router(employee_router)
app.include_router(attendance_router)
app.include_router(payroll_router)


