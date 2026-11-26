from typing import Optional
from pydantic import ConfigDict, Field, BaseModel
from datetime import datetime


class OrderBase(BaseModel):
    number_order: str = Field(min_length=2, max_length=50)
    address: str = Field(min_length=2, max_length=150) # адреса замовлення




class OrderCreate(OrderBase):
    pass 





class OrderRead(OrderBase):
    id: int
    price_id: Optional[int] = None
    created_at: Optional[datetime] = None
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)



class OrderUpdate(BaseModel):
    number_order: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=150) # адреса замовлення
    is_active: Optional[bool] = Field(default=None)
    
    