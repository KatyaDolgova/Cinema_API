from fastapi import APIRouter, HTTPException, Depends
from datetime import datetime, date,  time, timedelta
from typing import Annotated
from sqlalchemy.orm import Session
from zoneinfo import ZoneInfo

from app.showtimes.schemas import ShowtimeResponse, SeatResponse
from app.db import get_session
from app.showtimes.repository import find_showtime_by_id, list_showtimes_in_range, list_seats_for_showtime

CINEMA_TIMEZONE = ZoneInfo("Europe/Moscow")
router = APIRouter(prefix="/showtimes", tags=["Showtimes"])

@router.get("/{showtime_id}", response_model= ShowtimeResponse)
def get_showtime(showtime_id: int, session: Annotated[Session, Depends(get_session)]):
    showtime = find_showtime_by_id(session, showtime_id)
    if showtime is None:
        raise HTTPException(status_code=404, detail="Showtime not found")
    return showtime

@router.get("",  response_model = list[ShowtimeResponse])
def list_showtimes(show_date: date, session: Annotated[Session, Depends(get_session)]):
    if show_date == date.max:
        raise HTTPException(status_code=422)
    start_at = datetime.combine(show_date, time.min, tzinfo=CINEMA_TIMEZONE)
    end_at = datetime.combine(
        show_date + timedelta(days=1),
        time.min,
        tzinfo=CINEMA_TIMEZONE,
)
    matching_showtime = list_showtimes_in_range(session, start_at, end_at)

    return matching_showtime

@router.get("/{showtime_id}/seats", response_model=list[SeatResponse])
def list_seats(
    showtime_id: int,
    session: Annotated[Session, Depends(get_session)]):
    seats = list_seats_for_showtime(session, showtime_id)
    if seats is None:
        raise HTTPException(status_code=404, detail="Showtime not found")
    return seats
