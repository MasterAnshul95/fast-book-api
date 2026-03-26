from fastapi import FastAPI
from app.router.expense_router import router
from app.core.database import Base,engine

app = FastAPI()

Base.metadata.create_all(bind = engine)

app.include_router(router)