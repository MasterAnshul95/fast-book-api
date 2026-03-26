from fastapi import FastAPI
from app.router.book_router import router
from app.core.database import Base,engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
