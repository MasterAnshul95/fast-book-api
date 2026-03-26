from pydantic import BaseModel,EmailStr
from datetime import datetime

class EmployeeCreate(BaseModel):
    name:str
    email:EmailStr
    department:str
    salary:int

class EmployeeResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    department:str
    salary:int
    is_active:bool
    created_at:datetime

    class Config():
        from_attributes = True

class PaginatedEmployeeResponse(BaseModel):
    total:int
    page:int
    page_size:int
    data:list[EmployeeResponse]

    