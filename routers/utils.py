import os
from datetime import datetime,timedelta
from dotenv import load_dotenv

from jose import jwt,JWTError
from passlib.context import CryptContext

load_dotenv()

pwd_context=CryptContext(schemes=["argon2"],deprecated="auto")

def hashed_password(plain_password:str)->str:
    """Convert plain text password -> hashed password for DB storage."""
    return pwd_context.hash(plain_password)


def verify_password(plain_password:str,hashed_password:str)->bool:
    """Check if a plain password matches the stored has (user during login). """
    return pwd_context.verify(plain_password,hashed_password)

# ___ JWT TOKEN -----------
SCERET_KEY =os.getenv("SECRET_KEY","fallback-secret")
ALGORITHM=os.getenv("ALGORITHM","HS256")
TOKEN_EXPIRE_MINUTES=int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES",30))

def create_access_token(data: dict)->str:
    """
    Generate a signed JWT access token.
    - data: usually {"sub": username}
    - token expires after ACCESS_TOKEN_EXPIRE_MINUTES (set in .env)
    """
    payload=data.copy()
    expire=datetime.utcnow()+timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    payload.update({"exp":expire})
    return jwt.encode(payload,SCERET_KEY,algorithm=ALGORITHM)
