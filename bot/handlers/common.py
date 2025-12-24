from aiogram import Router, types
from aiogram.filters import Command
import httpx
from aiogram import Router, F, types
from aiogram.filters import Command
from datetime import datetime
from app.core.config import settings

router = Router()

API_URL = "http://localhost:8000/api/v1"

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    kb = [
        [types.KeyboardButton(text="📅 Book")],
        [types.KeyboardButton(text="👤 My bookings")]
    ]
    keyboard = types.ReplyKeyboardMarkup(
        keyboard=kb, 
        resize_keyboard=True,
        input_field_placeholder="Choose an action"
    )
    
    await message.answer(
        "Hi! I'm **BookingBot**.\n\n"
        "I will help you book a time slot and select a convenient option based on your preferences.",
        reply_markup=keyboard,
        parse_mode="Markdown"  
    )

@router.message(F.text.in_({"👤 My bookings", "👤 My Bookings"}))
async def my_bookings(message: types.Message):
    user_id = message.from_user.id
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{API_URL}/bookings/user/{user_id}")
            
            if response.status_code == 200:
                bookings = response.json()
                if not bookings:
                    await message.answer("You don't have any bookings yet.")
                    return

                text = "📂 **Your bookings:**\n\n"
                
                for b in bookings:
                    start = datetime.fromisoformat(b['start_time'])
                    date_str = start.strftime("%d.%m.%Y")
                    time_str = start.strftime("%H:%M")
                    
                    status_icon = "✅" if b['is_paid'] else "⏳"
                    status_text = "Paid" if b['is_paid'] else "Awaiting payment"
                    if b['status'] == 'cancelled':
                        status_icon = "❌"
                        status_text = "Cancelled"

                    text += (
                        f"{status_icon} **{date_str} at {time_str}**\n"
                        f"Status: {status_text}\n"
                        f"-------------------\n"
                    )
                
                await message.answer(text, parse_mode="Markdown")
            else:
                await message.answer("Failed to retrieve data.")
                
        except Exception as e:
            await message.answer(f"Connection error: {e}")