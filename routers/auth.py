from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from Database.database import get_db
from Database.models import User
from Database.schemas import UserCreate, UserResponse, LoginRequest, TokenResponse
from routers.utils import hashed_password, verify_password, create_access_token
from Database.dependencies import get_current_user

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user"
)


def register_user(user_data: UserCreate, db: Session = Depends(get_db)):

    # 1. Check if username already exists
    existing_username = db.query(User).filter(User.user_name == user_data.user_name).first()
    if existing_username:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already taken. Please choose a different one."
        )

    # 2. Check if email already exists
    existing_email = db.query(User).filter(User.email == user_data.email).first()
    if existing_email:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email is already registered. Please use a different email."
        )

    # 3. Hash the plain text password
    hashed = hashed_password(user_data.password)

    # 4. Create new User object
    new_user = User(
        user_name=user_data.user_name,
        email=user_data.email,
        full_name=user_data.full_name,
        hashed_password=hashed
    )

    # 5. Save to database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)  # get auto-generated id and created_at from DB

    return new_user



@router.post("/login", response_model=TokenResponse,
             status_code=status.HTTP_200_OK,
             summary="Login and get access token"
             )

def login_user(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
   
    user = db.query(User).filter(User.user_name == form_data.username).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password."
            
        )
    if not verify_password(form_data.password,user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password. "
        )

    access_token=create_access_token(data={"sub":user.user_name})
    return TokenResponse(access_token=access_token,token_type="bearer")

@router.get("/me",
            response_model=UserResponse,
            status_code=status.HTTP_200_OK,
            summary="Get current logged-in user (requires JWT token)"
            )
def get_me(current_user:User=Depends(get_current_user)):

    return current_user