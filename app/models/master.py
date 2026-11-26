from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timezone
if TYPE_CHECKING:
    from app.models.service import Service





class MasterBase(SQLModel):
    first_name: str = Field(min_length=2, max_length=50) # ім'я
    last_name: str = Field(min_length=2, max_length=50) # прізвище
    phone: str = Field(min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50, unique= True)
    opening_hours: str = Field(min_length=2, max_length=100) # час роботи
    position: str = Field(min_length=2, max_length=100) # посада
    is_active: bool = Field(default=True)





class Master(MasterBase, table=True): # мастер
    __tablename__ = 'masters'
    id: Optional[int] = Field(default=None, primary_key=True)

    service_id: Optional[int] = Field(default=None, foreign_key='services.id')
    service: Optional['Service'] = Relationship(back_populates='master')




class MasterCreate(MasterBase):
    # створити
    pass 



class MasterRead(MasterBase):
    # переглянути
    id: int
    service_id: Optional[int] = None



class MasterUpdate(SQLModel):
    phone: Optional[str] = Field(default=None, min_length=2, max_length=50)
    email: Optional[str] = Field(default=None, max_length=50, unique= True)
    opening_hours: Optional[str] = Field(default=None, min_length=2, max_length=100) # час роботи
    position: Optional[str] = Field(default=None, min_length=2, max_length=100) # посада
    is_active: Optional[bool] = Field(default=None)

    