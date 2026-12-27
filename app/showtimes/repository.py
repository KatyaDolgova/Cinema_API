from sqlalchemy import select
from sqlalchemy.orm import Session

from app.showtimes.models import Movie, Showtime, Hall

def find_showtime_by_id(session: Session, showtime_id: int):
    statement = (
        select(Showtime.id, Movie.title.label("movie_title"), Showtime.starts_at, Hall.name.label("hall_name"))
        .select_from(Showtime)
        .join(Movie, Movie.id == Showtime.movie_id)
        .join(Hall, Hall.id == Showtime.hall_id)
        .where(Showtime.id == showtime_id)
    )

    return session.execute(statement).mappings().one_or_none()