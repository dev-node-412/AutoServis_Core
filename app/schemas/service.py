from typing import Optional 
from pydantic import ConfigDict, Field, BaseModel





class ServiceBase(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    address: str = Field(min_length=2, max_length=250)
    opening_hours: str = Field(min_length=2, max_length=100) # час роботи
    email: Optional[str] = Field(default=None, max_length=50)
    phone: str = Field(min_length=2, max_length=100)
    city_id: Optional[int] = None





class ServiceCreate(ServiceBase):
    pass





class ServiceRead(ServiceBase):
    id: int
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)



class ServiceUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=250)
    opening_hours: Optional[str] = Field(default=None, min_length=2, max_length=100) # час роботи
    email: Optional[str] = Field(default=None, max_length=50)
    phone: Optional[str] = Field(default=None, min_length=2, max_length=100)
    is_active: Optional[bool] = Field(default=None)
    city_id: Optional[int] = None