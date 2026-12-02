from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session
from data.database import Base, engine, SessionLocal
from model.models import Movie, Link, Tag, Rating
from importDataCSV import CsvImporter


Base.metadata.create_all(bind=engine)

importer = CsvImporter()
importer.import_all()

# API
app = FastAPI()


# Funkcja udostępniająca połączenie z bazą danych
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# strona główna
@app.get("/")
# funkcja dla strony głównej
def home():
    # wyświetlenie tekstu
    return {"hello": "world"}


# strona wyświetlająca dane o filmach
@app.get("/movies")
def Movies(db: Session = Depends(get_db)):
    movies = db.query(Movie).all()

    return [
        {
            "movieId": movie.movieID,
            "title": movie.title,
            "genres": movie.genres
        }
        for movie in movies
    ]


# strona wyświetlająca linki
@app.get("/links")
# funkcja wyświetlająca linki
def Links(db: Session = Depends(get_db)):
    links = db.query(Link).all()
    return [
        {
            "movieId": link.movieId,
            "imdbId": link.imdbId,
            "tmdbId": link.tmdbId
        }
        for link in links
    ]


# strona wyświetlająca oceny filmów
@app.get("/ratings")
# funkcja wyświetlająca oceny filmów
def Ratings(db: Session = Depends(get_db)):
    ratings = db.query(Rating).all()
    return [
        {
            "userId": rating.userId,
            "movieId": rating.movieId,
            "rating": rating.rating,
            "timestamp": rating.timestamp
        }
        for rating in ratings
    ]


# strona wyświetlająca tagi o filmach
@app.get("/tags")
# funkcja wyświetlająca tagi o filmów
def Tags(db: Session = Depends(get_db)):
    tags = db.query(Tag).all()
    return [
        {
            "userId": tag.userId,
            "movieId": tag.movieId,
            "tag": tag.tag,
            "timestamp": tag.timestamp
        }
        for tag in tags
    ]
