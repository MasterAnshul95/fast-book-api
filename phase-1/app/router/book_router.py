from app.models.book_model import Book
from app.services.book_service import create_book,get_books,get_book_by_id,update_book,delete_book
from fastapi import APIRouter

router = APIRouter()

@router.post("/books")
def create_book_router(data:Book):
    return create_book(data)

@router.get("/books")
def get_books_router():
    return get_books()

@router.get("/books/{id}")
def create_book_id_router(id:int):
    return get_book_by_id(id)

@router.put("/books/{id}")
def update_book_router(id:int,data:Book):
    return update_book(id,data)

@router.delete("/books/{id}")
def delete_book_router(id:int):
    return delete_book(id)

