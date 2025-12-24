from aiogram.fsm.state import StatesGroup, State

class BookingFlow(StatesGroup):
    choosing_date = State() 
    choosing_time = State() 
    confirming = State()