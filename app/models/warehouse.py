from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone

from app.models.links import WarehousePart
if TYPE_CHECKING:
    from app.models.city import City
    from app.models.part import Part




class WarehouseBase(SQLModel):
    name: str = Field(min_length=2, max_length=50)
    address: str = Field(min_length=2, max_length=150)
    phone: str = Field(min_length=2, max_length=150)
    email: Optional[str] = Field(default=None, max_length=50, unique=True)
    opening_hours: str = Field(min_length=2, max_length=100) # час роботи
    is_active: bool = Field(default=True)







class Warehouse(WarehouseBase, table=True): # склад
    __tablename__ = 'warehouses'
    id: Optional[int] = Field(default=None, primary_key=True)

    city_id: Optional[int] = Field(default=None, foreign_key='citys.id')
    city: Optional['City'] = Relationship(back_populates='warehouses')
    parts: list['Part'] = Relationship(back_populates='warehouses', link_model=WarehousePart)




class WarehouseCreate(WarehouseBase):
    pass 




class WarehouseRead(WarehouseBase):
    id: int
    city_id: Optional[int] = Field(default=None)




class WarehouseUpdate(SQLModel):
    # оновлення
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=150)
    phone: Optional[str] = Field(default=None, min_length=2, max_length=150)
    email: Optional[str] = Field(default=None, max_length=50, unique=True)
    opening_hours: Optional[str] = Field(default=None, min_length=2, max_length=100) # час роботи
    is_active: Optional[bool] = Field(default=None)
