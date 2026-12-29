from sqlalchemy import select
from sqlalchemy.orm import Session
from datetime import datetime

from app.showtimes.models import Movie, Showtime, Hall, Seat

def find_showtime_by_id(session: Session, showtime_id: int):
    statement = (
        select(Showtime.id, Movie.title.label("movie_title"), Showtime.starts_at, Hall.name.label("hall_name"))
        .select_from(Showtime)
        .join(Movie, Movie.id == Showtime.movie_id)
        .join(Hall, Hall.id == Showtime.hall_id)
        .where(Showtime.id == showtime_id)
    )

    return session.execute(statement).mappings().one_or_none()

def list_showtimes_in_range(session:Session, start_at: datetime, end_at: datetime):
    statement = (
        select(Showtime.id, Movie.title.label("movie_title"), Showtime.starts_at, Hall.name.label("hall_name"))
        .select_from(Showtime)
        .join(Movie, Movie.id == Showtime.movie_id)
        .join(Hall, Hall.id == Showtime.hall_id)
        .where(
            Showtime.starts_at >= start_at,
            Showtime.starts_at < end_at,
        )
        .order_by(Showtime.starts_at, Showtime.id)
    )
    return session.execute(statement).mappings().all()

def list_seats_for_showtime(session: Session, showtime_id: int):
    statement = (
        select(Seat.id.label("seat_id"), Seat.row_number, Seat.seat_number)
        .select_from(Showtime)
        .outerjoin(Seat, Seat.hall_id == Showtime.hall_id)
        .where(Showtime.id == showtime_id)
        .order_by(Seat.row_number, Seat.seat_number)
    )
    rows = session.execute(statement).mappings().all()

    if not rows:
        return None
    return [row for row in rows if row["seat_id"] is not None]