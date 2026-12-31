from sqlalchemy import ForeignKey, Integer, Text, DateTime, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

from app.db import Base

class Movie(Base):
    __tablename__ = "movies"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(Text, nullable=False)
    description: Mapped[str|None] = mapped_column(Text, nullable=True)

class Showtime(Base):
    __tablename__ = "showtimes"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone = True), nullable=False)
    movie_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("movies.id"),
        nullable=False,
    )
    hall_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("halls.id", name="showtimes_hall_id_fkey"),
        nullable=False,
        )

class Hall(Base):
    __tablename__ = "halls"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)

class Seat(Base):
    __tablename__ = "seats"
    __table_args__ = (
        UniqueConstraint("hall_id", "row_number", "seat_number", name= "uq_seats_hall_row_number"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    hall_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("halls.id", name= "seats_hall_id_key"),
        nullable=False,
    )
    row_number: Mapped[int] =mapped_column(Integer, nullable=False)
    seat_number: Mapped[int] = mapped_column(Integer, nullable=False)

class SeatReservation(Base):
    __tablename__ = "seat_reservations"
    __table_args__ = (
    UniqueConstraint("showtime_id", "seat_id", name="uq_seat_reservations_showtime_seat"),
)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    showtime_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("showtimes.id", name="seat_reservations_showtime_id_fkey"),
        nullable=False
    )
    seat_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("seats.id", name="seat_reservations_seat_id_fkey"),
        nullable=False
    )
    status: Mapped[str] = mapped_column(Text, nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True))

