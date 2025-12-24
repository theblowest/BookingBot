from datetime import datetime, timedelta, time
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.booking import Booking
from app.models.user import User

WORK_START = 9  
WORK_END = 18   
SLOT_DURATION = 60 

async def get_user_favorite_hour(db: AsyncSession, telegram_id: int) -> int | None:
    user_query = select(User.id).where(User.telegram_id == telegram_id)
    user_id = await db.scalar(user_query)
    
    if not user_id:
        return None

    query = (
        select(func.extract('hour', Booking.start_time).label('hour'))
        .where(Booking.user_id == user_id)
        .group_by('hour')
        .order_by(func.count().desc())
        .limit(1)
    )
    
    result = await db.execute(query)
    favorite_hour = result.scalar()
    return int(favorite_hour) if favorite_hour is not None else None


async def get_available_slots(db: AsyncSession, date: datetime.date, telegram_id: int | None = None):
    start_of_day = datetime.combine(date, time.min)
    end_of_day = datetime.combine(date, time.max)
    
    query = select(Booking).where(
        Booking.start_time >= start_of_day,
        Booking.start_time <= end_of_day,
        Booking.status != 'cancelled'
    )
    result = await db.execute(query)
    busy_slots = result.scalars().all()
    
    busy_hours = {b.start_time.hour for b in busy_slots}

    available_slots = []
    for hour in range(WORK_START, WORK_END):
        if hour not in busy_hours:
            slot_time = datetime.combine(date, time(hour, 0))
            available_slots.append(slot_time)

    if telegram_id:
        fav_hour = await get_user_favorite_hour(db, telegram_id)
        if fav_hour:
            available_slots.sort(key=lambda x: x.hour == fav_hour, reverse=True)

    return available_slots