from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone


if TYPE_CHECKING:
    from app.models.service import Service
    from app.models.warehouse import Warehouse




class CityBase(SQLModel):
    name: str = Field(min_length=2, max_length=50)
    is_active: bool = Field(default=True)







class City(CityBase, table=True): # город
    __tablename__ = 'citys'
    id: Optional[int] = Field(default=None, primary_key=True)

    services: list['Service'] = Relationship(back_populates='city')
    warehouses: list['Warehouse'] = Relationship(back_populates='city')




class CityCreate(CityBase):
    # створити
    pass 




class CityRead(CityBase):
    #переглянути
    id: int




class CityUpdate(SQLModel):
    # оновити
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    is_active: Optional[bool] = Field(default=None)
    






