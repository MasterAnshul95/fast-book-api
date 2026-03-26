from fastapi import FastAPI
from app.router.book_router import router

app = FastAPI()

app.include_router(router)