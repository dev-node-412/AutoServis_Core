from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
if TYPE_CHECKING:
    from app.models.order import Order




class ReviewBase(SQLModel):
    created_at: datetime = Field(default_factory=lambda:datetime.now(timezone.utc))
    text: str = Field(min_length=2, max_length=250)
    rating: Optional[int] = Field(default=None, ge=1, le= 5)
    is_active: bool = Field(default=True)




class Review(ReviewBase, table=True): # відгуки
    __tablename__ = 'reviews'
    id: Optional[int] = Field(default=None, primary_key=True)

    order_id: Optional[int] = Field(default=None, foreign_key='orders.id')
    order: Optional['Order'] = Relationship(back_populates='review')




class ReviewCreate(ReviewBase):
    # створити
    pass 



class ReviewRead(ReviewBase):
    # переглянути
    id: int
    order_id: Optional[int] = None



class ReviewUpdate(SQLModel):
    # оновлення
    text: Optional[str] = Field(default=None, min_length=2, max_length=250)
    rating: Optional[int] = Field(default=None, ge=1, le= 5)
    is_active: Optional[bool] = Field(default=None)
    
