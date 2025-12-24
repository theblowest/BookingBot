from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class BookingBase(BaseModel):
    start_time: datetime
    end_time: datetime

class BookingCreate(BookingBase):
    user_telegram_id: int

class BookingResponse(BookingBase):
    id: int
    status: str
    is_paid: bool
    payment_url: Optional[str] = None 

    class Config:
        from_attributes = True