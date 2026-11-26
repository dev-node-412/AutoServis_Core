
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlmodel import Session, select
from app.database import get_session
from passlib.context import CryptContext
from datetime import datetime, timedelta, timezone
from app.models.user import User
from app.enums import UserRole

import os
from dotenv import load_dotenv


load_dotenv()

SECRET_KEY = os.getenv('SECRET_KEY')  # Секретний ключ для підпису токена
if not SECRET_KEY or not SECRET_KEY.strip():
    raise ValueError('УВАГА! Секретний ключ відсутній')
ALGORITHM = os.getenv('ALGORITHM', "HS256")  # Алгоритм шифрування
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv('ACCESS_TOKEN_EXPIRE_MINUTES', '30'))  # Час життя токена (наприклад, 30 хвилин)

pwd_context = CryptContext(schemes=['bcrypt'], deprecated='auto')

# функція кешування
def hash_password(password:str) -> str:
    return pwd_context.hash(password)


# функція перевірки введеного пароля
def verify_password(plain_password:str, hashed_password:str) ->bool:
    return pwd_context.verify(plain_password, hashed_password)


# Функція створення JWT-токена
def create_access_token(data: dict, expires_delta: timedelta | None = None) -> str:
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        
    to_encode.update({"exp": expire})
    
    # Кодуємо словник у JWT-рядок за допомогою секретного ключа та алгоритму
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt



# Вказуємо шлях, куди клієнт має відправляти логін-запит для отримання токена
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Функція, яка перевіряє токен і повертає поточного авторизованого користувача
def get_current_user(
    token: str = Depends(oauth2_scheme), 
    session: Session = Depends(get_session)
) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Не вдалося підтвердити облікові дані",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Розшифровуємо токен за допомогою нашого SECRET_KEY та ALGORITHM
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # Шукаємо користувача в базі за email, який був захований у токені
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()
    
    if user is None or not user.is_active:
        raise credentials_exception
        
    return user



def get_current_admin(current_user: User = Depends(get_current_user)) -> User:
    # Перевіряємо поле ролі у цього конкретного користувача
    if current_user.role not in (UserRole.ADMIN, UserRole.DIRECTOR):
        raise HTTPException(status_code=403, detail="Доступ дозволено лише адміністратору!")
    return current_user


def require_roles(*allowed_roles: UserRole):
    def role_checker(current_user: User = Depends(get_current_user)):
        if current_user.role not in allowed_roles:
            raise HTTPException(status_code = status.HTTP_403_FORBIDDEN, 
                detail=f"Доступ заборонений")
        return current_user
    return role_checker


