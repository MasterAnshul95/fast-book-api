from fastapi import FastAPI
from app.routes.employee_router import router
from app.core.database import Base,engine

app = FastAPI()

Base.metadata.create_all(bind= engine)

app.include_router(router)