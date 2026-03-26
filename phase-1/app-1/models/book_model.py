from dataclasses import dataclass

@dataclass
class Book:
    id:int
    name:str
    price:int
    description:str
    active:bool
    author:str
    