from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime, date
from typing import Annotated
from sqlalchemy.orm import Session

from app.showtimes.schemas import ShowtimeResponse
from app.db import get_session
from app.showtimes.repository import find_showtime_by_id


router = APIRouter(prefix="/showtimes", tags=["Showtimes"])

showtimes = {
    1: {"id": 1, "movie_title": "Arrival", "hall_name": "Hall 1", "starts_at": datetime(2026, 12, 23, 18,30)},
    2: {"id": 2, "movie_title": "Interstellar", "hall_name": "Hall 2", "starts_at":datetime(2026, 12, 23, 21,00) },
}

@router.get("/{showtime_id}", response_model= ShowtimeResponse)
def get_showtime(showtime_id: int, session: Annotated[Session, Depends(get_session)]):
    showtime = find_showtime_by_id(session, showtime_id)
    if showtime is None:
        raise HTTPException(status_code=404, detail="Showtime not found")
    return showtime

@router.get("",  response_model = list[ShowtimeResponse])
def list_showtimes(show_date: date):
    matching_showtime = []

    for showtime in showtimes.values():
        if showtime["starts_at"].date() == show_date:
            matching_showtime.append(showtime)

    return matching_showtime
