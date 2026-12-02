from sqlalchemy import Float, String
from sqlalchemy.orm import Mapped, mapped_column
from data.database import Base


class Movie(Base):
    __tablename__ = "movies"

    movieID: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    genres: Mapped[str]


class Link(Base):
    __tablename__ = "links"

    movieId: Mapped[int] = mapped_column(primary_key=True)
    imdbId: Mapped[str]
    tmdbId: Mapped[str]


class Rating(Base):
    __tablename__ = "rankings"

    userId: Mapped[int] = mapped_column(primary_key=True)
    movieId: Mapped[int] = mapped_column(primary_key=True)
    rating: Mapped[float] = mapped_column(Float)
    timestamp: Mapped[int]


class Tag(Base):
    __tablename__ = "tags"

    userId: Mapped[int] = mapped_column(primary_key=True)
    movieId: Mapped[int] = mapped_column(primary_key=True)
    tag: Mapped[str] = mapped_column(String, primary_key=True)
    timestamp: Mapped[int]
