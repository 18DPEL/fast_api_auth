from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from sqlalchemy.orm import Session
from Database.database import get_db
from Database.models import User
from routers.utils import SCERET_KEY,ALGORITHM

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
        token:str=Depends(oauth2_scheme),
        db:Session=Depends(get_db))-> User:
    
    credentials_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials. Please log in again.",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # decode the JWT token
        payload=jwt.decode(token,SCERET_KEY, algorithms=[ALGORITHM])
        user_name:str=payload.get("sub")

        if user_name is None:
            raise credentials_exception
        
    except JWTError:

        #Token is expired,tamperd, or invalid
        raise credentials_exception
    
    user=db.query(User).filter(User.user_name==user_name).first()
    if user is None:
        raise credentials_exception
    return user


