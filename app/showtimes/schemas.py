from pydantic import BaseModel
from datetime import datetime

class ShowtimeResponse(BaseModel):
    id: int
    movie_title: str
    hall_name: str
    starts_at: datetime
    
class SeatResponse(BaseModel):
    seat_id: int
    row_number: int
    seat_number: int