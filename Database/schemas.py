

from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional


# ─────────────────────────────────────────────
# REQUEST schema — what the user sends to register
# ─────────────────────────────────────────────
class UserCreate(BaseModel):
    user_name:  str
    email:     EmailStr
    full_name: Optional[str] = None
    password:  str           # plain text, will be hashed before saving


# ─────────────────────────────────────────────
# RESPONSE schema — what the API returns back
# (never expose the hashed_password!)
# ─────────────────────────────────────────────
class UserResponse(BaseModel):
    id:         int
    user_name:   str
    email:      EmailStr
    full_name:  Optional[str]
    create_at: datetime

    class Config:
        from_attributes = True   # allows reading from SQLAlchemy model directly


# ─────────────────────────────────────────────
# LOGIN REQUEST — what the user sends to login
# ─────────────────────────────────────────────
class LoginRequest(BaseModel):
    user_name: str    # user logs in with username
    password: str    # plain text password


# ─────────────────────────────────────────────
# TOKEN RESPONSE — what the API returns after login
# ─────────────────────────────────────────────
class TokenResponse(BaseModel):
    access_token: str
    token_type:   str = "bearer"
