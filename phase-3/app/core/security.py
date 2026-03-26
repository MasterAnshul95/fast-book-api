from datetime import datetime,timedelta
from jose import jwt,JWTError
from passlib.context import CryptContext
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer
from app.core.config import SCREAT_KEY,ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

pwd_context = CryptContext(schemes=["bcrypt"],deprecated = "auto")

def hash_password(password):
    return pwd_context.hash(password)

def verify_password(password,hashed):
    return pwd_context.verify(password,hashed)

def create_access_token(data:dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow()+timedelta(hours=2)

    token = jwt.encode(payload,SCREAT_KEY,algorithm=ALGORITHM)

    return token

def decode_token(token:str):
    try:
        payload = jwt.decode(token,SCREAT_KEY,algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(status_code=404,detail="invalid token")