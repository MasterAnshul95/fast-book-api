from fastapi import FastAPI
from app.core.database import Base,engine
from app.router.auth_router import router as auth_router
from app.router.user_router import router as user_router
from fastapi.exceptions import RequestValidationError
from app.utils.exception_handler import validation_exception_handler
from app.middleware.logging_middleware import LoggingMiddleware

Base.metadata.create_all(bind=engine)

app =FastAPI()
app.add_middleware(LoggingMiddleware)
app.add_exception_handler(RequestValidationError,validation_exception_handler)

app.include_router(auth_router)
app.include_router(user_router) 