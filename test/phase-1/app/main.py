from fastapi import FastAPI
from app.router.expense_router import router

app = FastAPI()

app.include_router(router)