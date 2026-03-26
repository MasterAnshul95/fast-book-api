from pydantic import BaseModel

class BookCreate(BaseModel):
    name: str
    price: int
    author: str
    active: bool

class BookResponse(BookCreate):
    id:int

    class Config:
        from_attributes = True