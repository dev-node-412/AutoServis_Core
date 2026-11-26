from typing import Optional
from pydantic import ConfigDict, Field, BaseModel




class WarehouseBase(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    address: str = Field(min_length=2, max_length=150)
    phone: str = Field(min_length=2, max_length=150)
    email: Optional[str] = Field(default=None, max_length=50)
    opening_hours: str = Field(min_length=2, max_length=100) # час роботи




class WarehouseCreate(WarehouseBase):
    pass 





class WarehouseRead(WarehouseBase):
    id: int
    city_id: Optional[int] = Field(default=None)
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)





class WarehouseUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=150)
    phone: Optional[str] = Field(default=None, min_length=2, max_length=150)
    email: Optional[str] = Field(default=None, max_length=50)
    opening_hours: Optional[str] = Field(default=None, min_length=2, max_length=100) # час роботи
    is_active: Optional[bool] = Field(default=None)
