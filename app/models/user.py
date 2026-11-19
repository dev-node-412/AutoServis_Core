from sqlmodel import SQLModel, Field, Relationship 
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
from app.models.links import ServiceUser
if TYPE_CHECKING:
    from app.models.service import Service



class UserBase(SQLModel):
    first_name: str = Field(min_length=2, max_length=50) # ім'я
    last_name: str = Field(min_length=2, max_length=50) #прізвище
    phone: str = Field(min_length=2, max_length=50)
    email: str = Field(default=None, min_length=2, max_length=50, unique=True)
    role: str = Field(default='user', min_length=2, max_length=50)
    created_at: datetime = Field(default_factory=lambda:datetime.now(timezone.utc))
    is_active: bool = Field(default=True)






class User(UserBase, table=True):
    __tablename__ = 'users'
    id: Optional[int] = Field(default=None, primary_key=True)
    hashed_password: str

    services: list['Service'] = Relationship(back_populates='users', link_model=ServiceUser)





class UserCreate(UserBase):
    # створити
    password: str = Field(min_length=2, max_length=50)





class UserRead(UserBase):
    # переглядати
    id: int





class UserUpdate(SQLModel):
    # змінити
    first_name: Optional[str] = Field(default=None, min_length=2, max_length=50) # ім'я
    last_name: Optional[str] = Field(default=None, min_length=2, max_length=50) #прізвище
    phone: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, min_length=2, max_length=50, unique=True)
    role: Optional[str] = Field(default=None, min_length=2, max_length=50)
    is_active: Optional[bool] = Field(default=None)

    





