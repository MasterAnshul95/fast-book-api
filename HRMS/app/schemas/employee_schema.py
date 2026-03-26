from pydantic import BaseModel

class EmployeeCreate(BaseModel):
    name:str
    email:str
    department:str
    salary:int

class EmployeeResponse(BaseModel):
    id:int
    name:str
    email:str
    department:str
    salary:int
    created_by:int

    class Config():
        from_attributes = True