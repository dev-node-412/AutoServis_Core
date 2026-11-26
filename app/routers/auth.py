from datetime import timedelta
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlmodel import Session, select

from app.database import get_session
from app.models.user import User
from app.security import verify_password, create_access_token, ACCESS_TOKEN_EXPIRE_MINUTES



router = APIRouter(tags=["Auth"])



@router.post("/token")
def login_for_access_token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    session: Session = Depends(get_session)
):
    # У FastAPI OAuth2PasswordRequestForm передає логін у полі username (тут це буде email)
    statement = (select(User).where(User.is_active == True)
        .where(User.email == form_data.username))
    user = session.exec(statement).first()
    
    # Перевіряємо, чи існує користувач і чи збігається пароль
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неправильний email або пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Створюємо термін дії токена
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    # Генеруємо JWT-токен (в поле "sub" записуємо email)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}