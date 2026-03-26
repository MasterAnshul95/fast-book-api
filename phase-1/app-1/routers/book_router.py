from fastapi import APIRouter,status
from typing import List
from app.schemas.book_schema import BookCreate,BookResponse
from app.services.book_service import create_book,get_books,update_book,delete_book,get_book

router = APIRouter(prefix="/books",tags=["Books"])

@router.post("/",response_model=BookResponse,status_code=status.HTTP_201_CREATED)
def create_new_book(book:BookCreate):
    return create_book(book)

@router.get("/",response_model=List[BookResponse],status_code=status.HTTP_200_OK)
def fetch_books():
    return get_books()

@router.get("/{book_id}",response_model=BookResponse,status_code=status.HTTP_200_OK)
def fetch_book(book_id:int,book:BookCreate):
    return update_book(book_id,book)

@router.put("/{book_id}",response_model=BookResponse,status_code=status.HTTP_200_OK)
def modify_book(book_id:int,book:BookCreate):
    return update_book(book_id,book)

@router.delete("/{book_id}",response_model=BookResponse,status_code=status.HTTP_204_NO_CONTENT)
def remove_book(book_id:int):
    delete_book(book_id)
