from typing import Optional
from pydantic import Field, ConfigDict, BaseModel




class MasterBase(BaseModel):
    first_name: str = Field(min_length=2, max_length=50) # ім'я
    last_name: str = Field(min_length=2, max_length=50) # прізвище
    phone: str = Field(min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50)
    opening_hours: str = Field(min_length=2, max_length=100) # час роботи
    position: str = Field(min_length=2, max_length=100) # посада



class MasterCreate(MasterBase):
    pass




class MasterRead(MasterBase):
    is_active: Optional[bool] = Field(default=None)
    id: int
    service_id: Optional[int] = None
    model_config = ConfigDict(from_attributes=True)
    




class MasterUpdate(BaseModel):
    phone: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50)
    opening_hours: Optional[str] = Field(default=None, min_length=2, max_length=100) # час роботи
    position: Optional[str] = Field(default=None, min_length=2, max_length=100) # посада
    is_active: Optional[bool] = Field(default=None)

    