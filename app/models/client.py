from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
from app.models.links import ServiceClient

from app.models.car import Car
if TYPE_CHECKING:
    from app.models.service import Service



class ClientBase(SQLModel):
    first_name: str = Field(min_length=2, max_length=50) # ім'я
    last_name: str = Field(min_length=2, max_length=50) # прізвище
    phone: str = Field(min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50, unique=True)
    is_active: bool = Field(default=True)




class Client(ClientBase, table=True):
    __tablename__ = 'clients'
    id: Optional[int] = Field(default=None, primary_key=True)

    services: list['Service'] = Relationship(back_populates='clients', link_model=ServiceClient)
    car: Optional['Car'] = Relationship(back_populates='client')
    








class ClientCreate(ClientBase):
    # створити
    pass 




class ClientRead(ClientBase):
    id: int
    




class ClientUpdate(SQLModel):
    first_name: Optional[str] = Field(default=None, min_length=2, max_length=50) # ім'я
    last_name: Optional[str] = Field(default=None, min_length=2, max_length=50) # прізвище
    phone: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50)
    is_active: Optional[bool] = Field(default=None)
    