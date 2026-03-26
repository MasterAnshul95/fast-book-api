from sqlalchemy.orm import Session
from app.models.book_model import Book

# create book
def create_book(db:Session,data):
    create = Book(**data.dict())
    db.add(create)
    db.commit()
    db.refresh(create)

    return create

#  get all books 
def get_books(db:Session):
    return db.query(Book).all()

# get by id 
def get_book_by_id(db:Session,id:int):
    return db.query(Book).filter(Book.id == id).first()

# update by id 
def update_book(db:Session,id:int,data):
    updated = db.query(Book).filter(Book.id == id).first()
    if not updated:
        return None
    for key,value in data.dict().items():
        setattr(updated,key,value)
        db.commit()
        db.refresh(updated)

    return updated
    
#  delete book
def delete_book(id:int,db:Session):
    deleted = db.query(Book).filter(Book.id == id).first()
    if not deleted:
        return None
    db.delete(deleted)
    db.commit()

    return deleted