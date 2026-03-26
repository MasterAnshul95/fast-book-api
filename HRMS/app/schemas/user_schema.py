from pydantic import BaseModel,EmailStr

class CreateUser(BaseModel):
    name:str
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    role:str

    class Config():
        from_attributes =True

class LoginRequest(BaseModel):
    email:EmailStr
    password:str