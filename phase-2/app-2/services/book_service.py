from fastapi  import HTTPException
from app.repository import book_repository

# create book
def create_book(db,data):
    return book_repository.create_book(db,data)

# get all book
def get_books(db):
    return book_repository.get_books(db)

# get book by id
def get_book_by_id(id,db):
    book = book_repository.get_book_by_id(db,id)
    if not book:
        raise HTTPException(status_code=404,detail="Book not found..")
    return book
    
# update book
def update_book(id,data,db):
    book = book_repository.update_book(db,id,data)
    if not book:
        raise HTTPException(status_code=404,detail="Item not found")
    return book

# delete book 
def delete_book(id,db):
    book = book_repository.delete_book(id,db)
    if not book:
        raise HTTPException(status_code=404,detail="Book not found")
    return book