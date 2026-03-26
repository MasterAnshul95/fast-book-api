from fastapi import FastAPI
from app.routers.book_router import router as book_router
from app.middleware.logging import log_requests

app = FastAPI(
    title = "Book Api",
    version = "1.0.0"
    )

#middleware
app.middleware("http")(log_requests)

# routers 
app.include_router(book_router)

@app.get("/")
def health_check():
    return {"status":"Api Running.."}