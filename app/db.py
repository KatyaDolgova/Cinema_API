import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session
from collections.abc import Iterator

from fastapi import Request

def get_session(request: Request) -> Iterator[Session]:
    with Session(request.app.state.engine) as session:
        yield session

def create_database_engine():
    load_dotenv()
    return create_engine(os.environ["DATABASE_URL"])

class Base(DeclarativeBase):
    pass

