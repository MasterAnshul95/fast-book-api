from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.schemas.book_schema import BookCreate,BookResponse
from app.services import book_service
from app.core.database import get_db

router = APIRouter(prefix="/books",tags=["Books"])

@router.post("/",response_model=BookResponse)
def create_book_router(data:BookCreate,db:Session = Depends(get_db)):
    return book_service.create_book(db,data)

@router.get("/",response_model=list[BookResponse])
def get_books_router(db:Session = Depends(get_db)):
    return book_service.get_books(db)

@router.get("/{id}",response_model=BookResponse)
def get_book_by_id_router(id:int,db:Session=Depends(get_db)):
    return book_service.get_book_by_id(id,db)

@router.put("/{id}",response_model=BookResponse)
def update_book_router(id,data:BookCreate,db:Session = Depends(get_db)):
    return book_service.update_book(id,data,db)

@router.delete("/{id}",response_model=BookResponse)
def delete_book_router(id,db:Session = Depends(get_db)):
    return book_service.delete_book(id,db)