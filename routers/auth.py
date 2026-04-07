from fastapi import APIRouter, HTTPException, Depends
from sqlmodel import select
from app.database import SessionDep
from app.models import *
from app.auth import encrypt_password, verify_password, create_access_token, AuthDep
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from fastapi import status

auth_router = APIRouter(tags=["Authentication"])

@auth_router.post('/signup', status_code=status.HTTP_201_CREATED)
async def signup(db:SessionDep, user:UserCreate):
    try:
        user = User(
            username = user.username,
            email= user.email,
            password= encrypt_password(user.password)
        )
        db.add(user)
        db.commit()
        return f'{user.username} created'
        
    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail='username or email already exists',
            headers={"WWW-Authenticate": "Bearer"},
        )
    

@auth_router.post('/login', response_model=Token)
def login_user(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db:SessionDep):
    userlogin = db.exec(select(User).where(User.username == form_data.username)).one_or_none()
    if not userlogin or not verify_password(form_data.password, userlogin.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='bad username/password given',
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(data={"sub": str(userlogin.id)})
    return Token(access_token=access_token, token_type="bearer")
    