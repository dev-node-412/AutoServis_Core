from pydantic import Field, ConfigDict, BaseModel
from typing import Optional


class CarBase(BaseModel):
    car_make: str = Field(min_length=2, max_length=150) # марка авто
    number_auto: str = Field(min_length=2, max_length=15)
    vin_code: str = Field(min_length=2, max_length=50)
    type_of_fuel: Optional[str] = Field(default=None, min_length=2, max_length= 25) # вид палива
    mileage: Optional[int] = Field(default=None, ge=0) # пробіг авто
    


    


class CarCreate(CarBase):
    # сторити
    pass



class CarRead(CarBase):
    # переглянути
    id: int
    client_id: Optional[int] = None
    is_active: Optional[bool] = Field(default=None)

    model_config = ConfigDict(from_attributes=True)
    



class CarUpdate(BaseModel):
    # змінити
    car_make: Optional[str] = Field(default=None, min_length=2, max_length=150) # марка авто
    number_auto: Optional[str] = Field(default=None, min_length=2, max_length=15)
    type_of_fuel: Optional[str] = Field(default=None, min_length=2, max_length= 25) # вид палива
    mileage: Optional[int] = Field(default=None, ge=0) # пробіг авто
    is_active: Optional[bool] = Field(default=None)
    

