from fastapi import FastAPI
from app.showtimes.router import router as showtime_router

app= FastAPI(title="Cinema API")
app.include_router(showtime_router)