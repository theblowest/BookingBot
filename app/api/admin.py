# app/api/admin.py
from fastapi import APIRouter, Depends, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.session import get_db
from app.models.booking import Booking

router = APIRouter()

templates = Jinja2Templates(directory="app/templates")

@router.get("/admin", response_class=HTMLResponse)
async def read_admin_panel(request: Request, db: AsyncSession = Depends(get_db)):
    query = select(Booking).options(selectinload(Booking.user)).order_by(Booking.id.desc())
    
    result = await db.execute(query)
    bookings_list = result.scalars().all()

    return templates.TemplateResponse(
        name="admin.html", 
        context={"request": request, "bookings": bookings_list}
    )