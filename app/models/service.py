from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
from app.models.links import ServiceClient, ServiceUser, ServicePrice

from app.models.master import Master

from app.models.user import User

if TYPE_CHECKING:
    from app.models.city import City
    from app.models.client import Client
    from app.models.price import Price






class ServiceBase(SQLModel):
    name: str = Field(min_length=2, max_length=50)
    address: str = Field(min_length=2, max_length=250)
    opening_hours: str = Field(min_length=2, max_length=100) # час роботи
    email: Optional[str] = Field(default=None, max_length=50, unique=True)
    phone: str = Field(min_length=2, max_length=100)
    is_active: bool = Field(default=True)




class Service(ServiceBase, table=True):
    __tablename__ = 'services'
    id: Optional[int] = Field(default=None, primary_key=True)

    city_id: Optional[int] = Field(default=None, foreign_key='citys.id')
    city: Optional['City'] = Relationship(back_populates='services')
    clients: list['Client'] = Relationship(back_populates='services', link_model=ServiceClient)
    master: Optional['Master'] = Relationship(back_populates='service')
    prices: list['Price'] = Relationship(back_populates='services', link_model=ServicePrice)
    users: list['User'] = Relationship(back_populates='services', link_model=ServiceUser)









class ServiceCreate(ServiceBase):
    # створити
    pass 




class ServiceRead(ServiceBase):
    # переглянути
    id: int
    city_id: Optional[int] = None




class ServiceUpdate(SQLModel):
    # змінити
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=250)
    opening_hours: Optional[str] = Field(default=None, min_length=2, max_length=100) # час роботи
    email: Optional[str] = Field(default=None, max_length=50, unique=True)
    phone: Optional[str] = Field(default=None, min_length=2, max_length=100)
    is_active: Optional[bool] = Field(default=None)
