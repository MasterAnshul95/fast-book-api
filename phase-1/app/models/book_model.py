from pydantic import BaseModel

class Book(BaseModel):
    id:int
    name:str
    price:int
    active:bool
    author:str

