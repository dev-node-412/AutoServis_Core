from typing import Optional
from pydantic import Field, ConfigDict, BaseModel
from datetime import datetime
from app.enums import UserRole



class UserBase(BaseModel):
    first_name: str = Field(min_length=2, max_length=50) # ім'я
    last_name: str = Field(min_length=2, max_length=50) #прізвище
    phone: str = Field(min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, min_length=2, max_length=50)
    role: UserRole = Field(default= UserRole.USER)





class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=130)





class UserRead(UserBase):
    id: int
    created_at: Optional[datetime] = None
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)





class UserUpdate(BaseModel):
    first_name: Optional[str] = Field(default=None, min_length=2, max_length=50) # ім'я
    last_name: Optional[str] = Field(default=None, min_length=2, max_length=50) #прізвище
    phone: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, min_length=2, max_length=50)
    role: Optional[UserRole] = Field(default=None)
    is_active: Optional[bool] = Field(default=None)

        


