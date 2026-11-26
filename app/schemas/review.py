from typing import Optional
from pydantic import ConfigDict, Field, BaseModel
from datetime import datetime


# ВІДГУК

class ReviewBase(BaseModel):
    text: str = Field(min_length=2, max_length=250)
    rating: Optional[int] = Field(default=None, ge=1, le= 5)




class ReviewCreate(ReviewBase):
    pass 





class ReviewRead(ReviewBase):
    id: int
    order_id: Optional[int] = None
    created_at: Optional[datetime] = None
    is_active: Optional[bool] = Field(default=None)
    model_config = ConfigDict(from_attributes=True)





class ReviewUpdate(BaseModel):
    text: Optional[str] = Field(default=None, min_length=2, max_length=250)
    rating: Optional[int] = Field(default=None, ge=1, le= 5)
    is_active: Optional[bool] = Field(default=None)
        
    
