from fastapi import FastAPI
from app.routes.car_routes import router
from app.core.database import engine,Base

Base.metadata.create_all(bind=engine)
app = FastAPI()
app.include_router(router)
