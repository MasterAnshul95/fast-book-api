from pydantic import BaseModel

class CreateUser(BaseModel):
    email = str
    password = str
    username = str

class UserLogin(BaseModel):
    email:str
    password:str

class UserResponse(BaseModel):
    id:int
    email:str
    username:str

    class Config():
        from_attributes = True