from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
if TYPE_CHECKING:
    from app.models.order import Order



class CheckBase(SQLModel):
    number: str = Field(min_length=2, max_length=50)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    address: str = Field(min_length=2, max_length=150)
    total_sum: float = Field(ge=1)
    is_active: bool = Field(default=True)





class Check(CheckBase, table=True): # чек
    __tablename__ = 'checks'
    id: Optional[int] = Field(default=None, primary_key=True)

    order_id: Optional[int] = Field(default=None, foreign_key='orders.id')
    order: Optional['Order'] = Relationship(back_populates='check')






class CheckCreate(CheckBase):
    # створити
    pass 



class CheckRead(CheckBase):
    # переглянути
    id: int
    order_id: Optional[int] = None




class CheckUpdate(SQLModel):
    # оновити
    number: Optional[str] = Field(default=None, min_length=2, max_length=50)
    address: Optional[str] = Field(default=None, min_length=2, max_length=150)
    total_sum: Optional[float] = Field(default=None, ge=1)
    is_active: Optional[bool] = Field(default=None)
    
    