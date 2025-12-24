from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db 
from app.schemas.booking import BookingCreate, BookingResponse
from app.services import booking_service
from datetime import date, datetime
from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession
from app.services import schedule_service
from sqlalchemy import desc, select 
from app.models.booking import Booking
from app.models.user import User
from app.schemas.booking import BookingResponse

router = APIRouter()

@router.post("/bookings/", response_model=BookingResponse)
async def create_booking_endpoint(
    booking: BookingCreate, 
    db: AsyncSession = Depends(get_db)
):
    return await booking_service.create_booking(db, booking)

@router.get("/slots/", response_model=List[datetime])
async def get_slots(
    date: date,
    user_telegram_id: int = Query(None), 
    db: AsyncSession = Depends(get_db)
):
    return await schedule_service.get_available_slots(db, date, user_telegram_id)

@router.get("/bookings/user/{telegram_id}", response_model=List[BookingResponse])
async def get_user_bookings(
    telegram_id: int, 
    db: AsyncSession = Depends(get_db)
):

    result = await db.execute(select(User).where(User.telegram_id == telegram_id))
    user = result.scalar_one_or_none()
    
    if not user:
        return [] 

    query = select(Booking).where(
        Booking.user_id == user.id
    ).order_by(desc(Booking.start_time))
    
    result = await db.execute(query)
    bookings = result.scalars().all()
    
    return bookings