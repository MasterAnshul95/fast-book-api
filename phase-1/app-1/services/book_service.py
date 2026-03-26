from app.models.book_model import Book
from fastapi import HTTPException

books = []
next_id = 1

# create books
def create_book(data):
    global next_id

    book = Book(
        id=next_id,
        name=data.name,
        price=data.price,
        description=data.description,
        active=data.active,
        author=data.author
    )

    books.append(book)
    next_id += 1
    return book

# get all books
def get_books():
    return books
 
# get book by id
def get_book(book_id:int):
    for book in books:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404,detail="Book not found..")

# update book by id 
def update_book(book_id:int,data):
    for i,book in enumerate(books):
        if book.id == book_id:
            updated = Book(
                id = book_id,
                name=data.name,
                price=data.price,
                description=data.description,
                author=data.author,
                active=data.active
            )
            books[i] = updated
            return updated
        raise HTTPException(status_code=404,detail="Book not found..")
    
# delete book
def delete_book(book_id:int):
    for i,book in books:
        if book.id == book_id:
            deleted = books.pop(i)
            return deleted
    raise HTTPException(status_code=404,detail="Book not found..")
