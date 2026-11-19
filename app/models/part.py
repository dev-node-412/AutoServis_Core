from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
from app.models.links import WarehousePart
if TYPE_CHECKING:
    from app.models.warehouse import Warehouse










class PartBase(SQLModel):
    title: str = Field(min_length=2, max_length=150) # назва
    number_part: str = Field(min_length=2, max_length=100) # номер запчастини
    weight: str = Field(min_length=2, max_length=50) # маса
    volume_part: str = Field(min_length=2, max_length=50) # об'єм
    date_manufacture: str = Field(min_length=2, max_length=50) # дата виготовлення
    place_manufacture: str = Field(min_length=2, max_length=150) # місце виготовлення
    is_active: bool = Field(default=True)





class Part(PartBase, table=True): # запчастини
    __tablename__= 'parts'
    id: Optional[int] = Field(default=None, primary_key=True)

    warehouses: list['Warehouse'] = Relationship(back_populates='parts', link_model=WarehousePart)




class PartCreate(PartBase):
    # створити
    pass 



class PartRead(PartBase):
    # переглянути
    id: int


class PartUpdate(SQLModel):
    # змінити
    title: Optional[str] = Field(default=None, min_length=2, max_length=150) # назва
    number_part: Optional[str] = Field(default=None, min_length=2, max_length=100) # номер запчастини
    weight: Optional[str] = Field(default=None, min_length=2, max_length=50) # маса
    volume_part: Optional[str] = Field(default=None, min_length=2, max_length=50) # об'єм
    date_manufacture: Optional[str] = Field(default=None, min_length=2, max_length=50) # дата виготовлення
    place_manufacture: Optional[str] = Field(default=None, min_length=2, max_length=150) # місце виготовлення
    is_active: Optional[bool] = Field(default=None)
    
    