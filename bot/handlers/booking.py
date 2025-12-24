# bot/handlers/booking.py
import httpx
from datetime import datetime, timedelta
from aiogram import Router, F, types
from aiogram.fsm.context import FSMContext
from aiogram.utils.keyboard import InlineKeyboardBuilder
from bot.states import BookingFlow
from bot.keyboards import booking_kb
from app.core.config import settings

router = Router()

API_URL = "http://localhost:8000/api/v1"

@router.message(F.text == "📅 Book")
async def start_booking(message: types.Message, state: FSMContext):
    await message.answer(
        "Please choose a visit date:",
        reply_markup=booking_kb.get_dates_keyboard()
    )
    await state.set_state(BookingFlow.choosing_date)


@router.callback_query(BookingFlow.choosing_date, F.data.startswith("date_"))
async def date_selected(callback: types.CallbackQuery, state: FSMContext):
    selected_date_str = callback.data.split("_")[1]
    
    await state.update_data(selected_date=selected_date_str)
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(
                f"{API_URL}/slots/",
                params={
                    "date": selected_date_str,
                    "user_telegram_id": callback.from_user.id  
                }
            )
            response.raise_for_status()
            slots_data = response.json() 
            
            slots = [datetime.fromisoformat(ts) for ts in slots_data]
            
        except Exception as e:
            await callback.message.edit_text(f"Server connection error: {e}")
            return

    await callback.message.edit_text(
        f"Great! Available slots for {selected_date_str}:\n"
        f"(We selected the best options for you)",
        reply_markup=booking_kb.get_slots_keyboard(slots)
    )
    await state.set_state(BookingFlow.choosing_time)


@router.callback_query(BookingFlow.choosing_time, F.data.startswith("time_"))
async def time_selected(callback: types.CallbackQuery, state: FSMContext):
    selected_time_str = callback.data.split("_")[1]
    start_time = datetime.fromisoformat(selected_time_str)
    
    end_time = start_time + timedelta(hours=1) 

    payload = {
        "start_time": start_time.isoformat(),
        "end_time": end_time.isoformat(),
        "user_telegram_id": callback.from_user.id
    }

    await callback.message.edit_text("⏳ Creating your booking...")

    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(f"{API_URL}/bookings/", json=payload)
            
            if response.status_code == 200:
                booking_data = response.json()
                pay_url = booking_data.get("payment_url")
                
                kb = InlineKeyboardBuilder()
                if pay_url:
                    kb.button(text="💳 Pay by card", url=pay_url)
                else:
                    kb.button(text="⚠️ Error generating link", callback_data="error")
                
                kb.button(text="👌 Done", callback_data="booking_done")
                kb.adjust(1)
                
                await callback.message.edit_text(
                    f"✅ **Booking has been preliminarily created!**\n\n"
                    f"📅 Date: {start_time.strftime('%d.%m.%Y')}\n"
                    f"⏰ Time: {start_time.strftime('%H:%M')}\n\n"
                    f"To confirm, please complete the payment within 15 minutes.",
                    reply_markup=kb.as_markup(),
                    parse_mode="Markdown"
                )
            else:
                error_detail = response.json().get('detail', 'Unknown error')
                await callback.message.edit_text(f"❌ Failed to create booking: {error_detail}")
                
        except Exception as e:
            await callback.message.edit_text(f"Connection error: {e}")

    await state.clear()

@router.callback_query(F.data == "booking_done")
async def finish_booking(callback: types.CallbackQuery):
    await callback.answer()
    
    await callback.message.edit_text(
        "✅ **Order completed!**\n\n"
        "We will verify the payment shortly.\n"
        "You can check the booking status in the menu:\n"
        "👤 **My Bookings**"
    )
