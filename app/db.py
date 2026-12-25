import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

def create_database_engine():
    load_dotenv()
    return create_engine(os.environ["DATABASE_URL"])

class Base(DeclarativeBase):
    pass

