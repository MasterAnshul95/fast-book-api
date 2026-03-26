from app.models.book_model import Book
from fastapi import HTTPException

books = []
next_id = 1

# create book
def create_book(data):
    global next_id

    book = Book(
        id=next_id,
        name=data.name,
        price=data.price,
        active=data.active,
        author=data.author
    )

    books.append(book)
    next_id +=1

    return book

# get all books

def get_books():
    return books

# get book by id 
def get_book_by_id(id:int):
    for book in books:
        if book.id == id:
            return book
        
# update book 
def update_book(id:int,data:Book):
    for i,book in enumerate(books):
        if book.id == id:
            updated = Book(
                id=id,
        name=data.name,
        price=data.price,
        active=data.active,
        author=data.author
            )
            books[i]=updated
            return updated
    raise HTTPException(status_code=404,detail="Book not found!!")

#  delete book 
def delete_book(id:int):
    for i,book in enumerate(books):
        if book.id == id:
            deleted = books.pop(i)
            return deleted
