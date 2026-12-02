from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# tworzenie bazy danych
engine = create_engine("sqlite:///movies.db")

SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    pass
