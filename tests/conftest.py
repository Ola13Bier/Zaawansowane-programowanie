
import pytest

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from fastapi.testclient import TestClient

from data.database import Base
from model.models import Movie, Link, Rating, Tag
from main import app, get_db


# Tworzenie osobnej bazy testowej
@pytest.fixture
def db_session():
    test_engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    TestingSessionLocal = sessionmaker(bind=test_engine)

    Base.metadata.create_all(bind=test_engine)

    db = TestingSessionLocal()

    # Dane początkowe do testów
    db.add_all([
        Movie(movieID=1, title="Test Movie", genres="Comedy"),
        Link(movieId=1, imdbId="12345", tmdbId="67890"),
        Rating(userId=1, movieId=1, rating=4.5, timestamp=1000),
        Tag(userId=1, movieId=1, tag="funny", timestamp=1000)
    ])

    db.commit()

    yield db

    db.close()
    Base.metadata.drop_all(bind=test_engine)
    test_engine.dispose()


# Połączenie TestClient z bazą testową
@pytest.fixture
def client(db_session):

    def override_get_db():
        yield db_session

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
