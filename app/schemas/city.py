from typing import Optional
from pydantic import BaseModel, Field, ConfigDict




class CityBase(BaseModel):
    name: str = Field(min_length=2, max_length=50)



class CityCreate(CityBase):
    pass




class CityRead(CityBase):
    id: int
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)




class CityUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=2, max_length=50)
    is_active: Optional[bool] = Field(default=None)
        
    