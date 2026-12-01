
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.models import User
from app.schemas import UserCreate
from app.security import (
    hash_password,
    verify_password,
    create_access_token,
)
from app.users import get_session

router = APIRouter(tags=["JWT Authentication"])


class EmailLogin(BaseModel):
    email: EmailStr
    password: str


@router.post("/register", status_code=201)
def register(data: UserCreate, session: Session = Depends(get_session)):
    user = User(
        username=data.username,
        email=str(data.email),
        password_hash=hash_password(data.password),
    )
    session.add(user)

    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(
            status_code=409,
            detail="Username or email already exists",
        )

    session.refresh(user)
    return {
        "message": "Registration successful",
        "user_id": user.id,
    }


@router.post("/login")
def login(data: EmailLogin, session: Session = Depends(get_session)):
    user = session.scalar(
        select(User).where(User.email == str(data.email))
    )

    if user is None or not verify_password(
        data.password, user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password",
        )

    token = create_access_token(user.id)

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer",
    }
