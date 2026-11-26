from typing import Optional
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime


class CheckBase(BaseModel):
    number: str = Field(min_length=2, max_length=50)
    address: str = Field(min_length=2, max_length=150)
    total_sum: float = Field(ge=1)



class CheckCreate(CheckBase):
    # створити
    pass



class CheckRead(CheckBase):
    # переглядати
    id: int
    order_id: Optional[int] = None
    created_at: Optional[datetime] = None
    is_active: Optional[bool] = Field(default=None)
    
    model_config = ConfigDict(from_attributes=True)


class CheckUpdate(BaseModel):
    # змінити
    number: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=150)
    total_sum: Optional[float] = Field(default=None, ge=1)
    is_active: Optional[bool] = Field(default=None)
    