from fastapi import FastAPI
from app.api.endpoints import router as api_router
from app.api.admin import router as admin_router


app = FastAPI(title="BookingBot API")

app.include_router(api_router, prefix="/api/v1")
app.include_router(admin_router)

@app.get("/")
async def root():
    return {"message": "Booking API is running"}