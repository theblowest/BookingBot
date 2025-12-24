from datetime import datetime, timedelta
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder

def get_dates_keyboard():
    """
    Generates buttons: Today, Tomorrow, and the Day After Tomorrow.
    """
    builder = InlineKeyboardBuilder()
    today = datetime.now()
    
    for i in range(3):
        date = today + timedelta(days=i)
        date_str = date.strftime("%Y-%m-%d")  
        btn_text = date.strftime("%d.%m")   
        
        if i == 0: btn_text += " (Today)"
        if i == 1: btn_text += " (Tomorrow)"
        
        builder.button(text=btn_text, callback_data=f"date_{date_str}")
    
    builder.adjust(1)  
    return builder.as_markup()

def get_slots_keyboard(slots: list[datetime]):
    """
    Creates buttons from a list of available datetime slots.
    """
    builder = InlineKeyboardBuilder()
    
    if not slots:
        builder.button(text="No available slots 😔", callback_data="no_slots")
    else:
        for slot in slots:
            time_text = slot.strftime("%H:%M")
            full_data = slot.strftime("%Y-%m-%dT%H:%M:%S")
            
            builder.button(text=time_text, callback_data=f"time_{full_data}")
            
    builder.adjust(3)
    builder.row(InlineKeyboardButton(text="🔙 Back", callback_data="back_to_dates"))
    return builder.as_markup()
