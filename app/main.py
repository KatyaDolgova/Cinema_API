from fastapi import FastAPI
from app.showtimes.router import router as showtime_router
from app.db import create_database_engine
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    engine = create_database_engine()
    app.state.engine = engine
    try:
        yield
    finally:
        engine.dispose()


app= FastAPI(title="Cinema API", lifespan=lifespan)
app.include_router(showtime_router)