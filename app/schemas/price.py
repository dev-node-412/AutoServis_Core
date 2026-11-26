from typing import Optional
from pydantic import Field, ConfigDict, BaseModel
from datetime import datetime




class PriceBase(BaseModel):
    amount: float = Field(ge=1) # ціна
    price_type: str = Field(default='роздрібна', min_length=2, max_length=15)
    currency: str = Field(default='UAH', min_length=2, max_length=15)





class PriceCreate(PriceBase):
    pass 






class PriceRead(PriceBase):
    id: int
    valid_from: Optional[datetime] = None
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)




class PriceUpdate(BaseModel):
    amount: Optional[float] = Field(default=None, ge=1) # ціна
    price_type: Optional[str] = Field(default=None, min_length=2, max_length=15)
    currency: Optional[str] = Field(default=None, min_length=2, max_length=15)
    is_active: Optional[bool] = Field(default=None)
    