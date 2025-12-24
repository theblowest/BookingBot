from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.booking import Booking
from app.models.user import User
from app.schemas.booking import BookingCreate
from datetime import datetime
from sqlalchemy import select, and_, or_
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException

from app.models.booking import Booking
from app.models.user import User
from app.schemas.booking import BookingCreate
from app.services import payment_service

async def create_booking(db: AsyncSession, booking_data: BookingCreate):
    result = await db.execute(select(User).where(User.telegram_id == booking_data.user_telegram_id))
    user = result.scalar_one_or_none()
    
    if not user:
        user = User(telegram_id=booking_data.user_telegram_id)
        db.add(user)
        await db.commit()
        await db.refresh(user)

    new_booking = Booking(
        user_id=user.id,
        start_time=booking_data.start_time,
        end_time=booking_data.end_time,
        status="pending"
    )
    
    db.add(new_booking)
    await db.commit()
    await db.refresh(new_booking)
    return new_booking

async def check_availability(db: AsyncSession, start_time: datetime, end_time: datetime):
    query = select(Booking).where(
        and_(
            Booking.status != "cancelled",  
            Booking.start_time < end_time,  
            Booking.end_time > start_time
        )
    )
    result = await db.execute(query)
    existing_booking = result.scalars().first()
    
    if existing_booking:
        raise HTTPException(status_code=400, detail="This slot is already taken.")
    return True

async def create_booking(db: AsyncSession, booking_data: BookingCreate):
    await check_availability(db, booking_data.start_time, booking_data.end_time)

    result = await db.execute(select(User).where(User.telegram_id == booking_data.user_telegram_id))
    user = result.scalar_one_or_none()
    
    if not user:
        user = User(telegram_id=booking_data.user_telegram_id)
        db.add(user)
        await db.commit()
        await db.refresh(user)

    new_booking = Booking(
        user_id=user.id,
        start_time=booking_data.start_time,
        end_time=booking_data.end_time,
        status="pending"
    )
    
    db.add(new_booking)
    await db.commit()
    await db.refresh(new_booking)
    return new_booking

async def create_booking(db: AsyncSession, booking_data: BookingCreate):
    await check_availability(db, booking_data.start_time, booking_data.end_time)

    result = await db.execute(select(User).where(User.telegram_id == booking_data.user_telegram_id))
    user = result.scalar_one_or_none()
    
    if not user:
        user = User(telegram_id=booking_data.user_telegram_id)
        db.add(user)
        await db.commit()
        await db.refresh(user)

    new_booking = Booking(
        user_id=user.id,
        start_time=booking_data.start_time,
        end_time=booking_data.end_time,
        status="pending"
    )
    db.add(new_booking)
    await db.commit()
    await db.refresh(new_booking)

    payment_url = await payment_service.create_checkout_session(new_booking.id)    
    booking_dict = new_booking.__dict__.copy() 
    booking_dict["payment_url"] = payment_url
    
    return booking_dict