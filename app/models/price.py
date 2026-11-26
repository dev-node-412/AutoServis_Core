from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone


from app.models.links import ServicePrice
if TYPE_CHECKING:
    from app.models.service import Service
    from app.models.order import Order



class PriceBase(SQLModel):
    amount: float = Field(ge=1) # ціна
    price_type: str = Field(default='роздрібна', min_length=2, max_length=15)
    currency: str = Field(default='UAH', min_length=2, max_length=15)
    valid_from: datetime = Field(default_factory=lambda:datetime.now(timezone.utc))
    is_active: bool = Field(default=True)







class Price(PriceBase, table=True):
    __tablename__ = 'prices'
    id: Optional[int] = Field(default=None, primary_key=True)

    services: list['Service'] = Relationship(back_populates='prices', link_model=ServicePrice)
    order: Optional['Order'] = Relationship(back_populates='price')









class PriceCreate(PriceBase):
    # створити
    pass 



class PriceRead(PriceBase):
    # читати
    id: int



class PriceUpdate(SQLModel):
    # оновити
    amount: Optional[float] = Field(default=None, ge=1) # ціна
    price_type: Optional[str] = Field(default=None, min_length=2, max_length=15)
    currency: Optional[str] = Field(default=None, min_length=2, max_length=15)
    is_active: Optional[bool] = Field(default=None)
    
    