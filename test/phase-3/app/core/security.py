from datetime import datetime,timedelta
from passlib.context import CryptContext
from jose import jwt
from fastapi import Depends,HTTPException


SCERET_KEY = "165SD416CSDWC"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"],deprecated = "auto")



def hash_password(password):
    return pwd_context.hash(password)

def verify_password(plain,password):
    return pwd_context.verify(plain,password)

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=60)
    to_encode.update({"exp":expire})
    return jwt.encode(to_encode,SCERET_KEY,algorithm=ALGORITHM)
