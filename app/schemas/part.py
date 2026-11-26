from typing import Optional
from pydantic import BaseModel, ConfigDict, Field





class PartBase(BaseModel):
    title: str = Field(min_length=2, max_length=150) # назва
    number_part: str = Field(min_length=2, max_length=100) # номер запчастини
    weight: str = Field(min_length=2, max_length=50) # маса
    volume_part: str = Field(min_length=2, max_length=50) # об'єм
    date_manufacture: str = Field(min_length=2, max_length=50) # дата виготовлення
    place_manufacture: str = Field(min_length=2, max_length=150) # місце виготовлення






class PartCreate(PartBase):
    pass 





class PartRead(PartBase):
    id: int
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)




class PartUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=2, max_length=150) # назва
    weight: Optional[str] = Field(default=None, min_length=2, max_length=50) # маса
    volume_part: Optional[str] = Field(default=None, min_length=2, max_length=50) # об'єм
    is_active: Optional[bool] = Field(default=None)
    