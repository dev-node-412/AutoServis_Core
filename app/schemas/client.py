from typing import Optional
from pydantic import BaseModel, ConfigDict, Field




class ClientBase(BaseModel):
    first_name: str = Field(min_length=2, max_length=50) # ім'я
    last_name: str = Field(min_length=2, max_length=50) # прізвище
    phone: str = Field(min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50)
    

class ClientCreate(ClientBase):
    pass 


class ClientRead(ClientBase):
    id: int
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)


class ClientUpdate(BaseModel):
    first_name: Optional[str] = Field(default=None, min_length=2, max_length=50) # ім'я
    last_name: Optional[str] = Field(default=None, min_length=2, max_length=50) # прізвище
    phone: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50)
    is_active: Optional[bool] = Field(default=None)