from pydantic import BaseModel

class CarCreate(BaseModel):
    name:str
    price:int
    active:bool
    hp:int

class CarResponse(CarCreate):
    id:int

    class Config():
        from_attributes = True