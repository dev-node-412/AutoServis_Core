from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone


if TYPE_CHECKING:
    from app.models.price import Price
    from app.models.review import Review
    from app.models.check import Check




class OrderBase(SQLModel):
    number_order: str = Field(min_length=2, max_length=50)
    created_at: datetime = Field(default_factory=lambda:datetime.now(timezone.utc)) # час замовленя
    address: str = Field(min_length=2, max_length=150) # адреса замовлення
    is_active: bool = Field(default=True)








class Order(OrderBase, table=True):
    __tablename__ = 'orders'
    id: Optional[int] = Field(default=None, primary_key=True)

    price_id: Optional[int] = Field(default=None, foreign_key='prices.id')
    price: Optional['Price'] = Relationship(back_populates='order')
    review: Optional['Review'] = Relationship(back_populates='order')
    check: Optional['Check'] = Relationship(back_populates='order')



class OrderCreate(OrderBase):
    # створити
    pass 




class OrderRead(OrderBase):
    # переглянути
    id: int
    price_id: Optional[int] = None



class OrderUpdate(SQLModel):
    # змінити
    number_order: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=150) # адреса замовлення
    is_active: Optional[bool] = Field(default=None)
    
    