from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt,JWTError

from app.core.database import get_db
from app.core.security import SCERET_KEY,ALGORITHM
from app.repository import expense_repository

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

def get_current_user(token:str = Depends(oauth2_scheme),db = Depends(get_db)):
    try:
        payload = jwt.decode(token,SCERET_KEY,algorithms=[ALGORITHM])
        user_id = payload.get("user_id")
        if user_id is None:
            raise HTTPException(status_code=404,detail="invalid token")
    except JWTError:
        raise HTTPException(status_code=401,detail="token invalid")
    user = expense_repository.get_user_by_id(db,user_id)

    if not user:
        raise HTTPException(status_code=401,detail="user not found..")
    
    return user