from pydantic import BaseModel,Field

class BookCreate(BaseModel):
    name:str = Field(min_length=3)
    price:int =Field(gt=20)
    description:str 
    active:bool
    author:str

class BookResponse(BaseModel):
    id:int
    name:str
    price:int
    description:str
    active:bool
    author:str