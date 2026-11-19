from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
if TYPE_CHECKING:
    from app.models.client import Client



class CarBase(SQLModel):
    car_make: str = Field(min_length=2, max_length=150) # марка авто
    number_auto: str = Field(min_length=2, max_length=15)
    vin_code: str = Field(min_length=2, max_length=50)
    type_of_fuel: Optional[str] = Field(min_length=2, max_length= 25) # вид палива
    mileage: Optional[str] = Field(min_length=2, max_length=50) # пробіг авто
    is_active: bool = Field(default=True)






class Car(CarBase, table=True): # авто
    __tablename__ = 'cars'
    id: Optional[int] = Field(default=None, primary_key=True)

    client_id: Optional[int] = Field(default=None, foreign_key='clients.id')
    client: Optional['Client'] = Relationship(back_populates='car')










class CarCreate(CarBase):
    # створити
    pass 




class CarRead(CarBase):
    id: int
    client_id: int



class CarUpdate(SQLModel):
    # оновити
    car_make: Optional[str] = Field(default=None, min_length=2, max_length=150) # марка авто
    number_auto: Optional[str] = Field(default=None, min_length=2, max_length=15)
    type_of_fuel: Optional[str] = Field(default=None, min_length=2, max_length= 25) # вид палива
    mileage: Optional[str] = Field(default=None, min_length=2, max_length=50) # пробіг авто
    is_active: Optional[bool] = Field(default=None)
    
    
    