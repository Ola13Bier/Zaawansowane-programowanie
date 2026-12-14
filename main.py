from fastapi import Depends, FastAPI, HTTPException, Response
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from data.database import SessionLocal
from model.models import Movie, Link, Tag, Rating
from pydantic import BaseModel

# database_exists = os.path.exists("movies.db")

# Base.metadata.create_all(bind=engine)

# if not database_exists:
#    importer = CsvImporter()
#    importer.import_all()

# API
app = FastAPI()


# Funkcja udostępniająca połączenie z bazą danych
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Dane filmu
class MovieData(BaseModel):
    title: str
    genres: str


# Dane linku
class LinkData(BaseModel):
    imdbId: str
    tmdbId: str


# Dane oceny
class RatingData(BaseModel):
    rating: float
    timestamp: int


# Dane tagu
class TagData(BaseModel):
    tag: str
    timestamp: int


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


# POST - dodawanie filmu
@app.post("/movies", status_code=201)
def add_movie(movie_id: int, data: MovieData,
              db: Session = Depends(get_db)):

    movie = Movie(
        movieID=movie_id,
        title=data.title,
        genres=data.genres
    )

    db.add(movie)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Movie already exists")

    return {"message": "Movie added successfully"}


# READ ITEM - pobieranie jednego filmu
@app.get("/movies/{movie_id}")
def get_movie(movie_id: int, db: Session = Depends(get_db)):

    movie = db.get(Movie, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")

    return {
        "movieId": movie.movieID,
        "title": movie.title,
        "genres": movie.genres
    }


# PUT - aktualizacja filmu
@app.put("/movies/{movie_id}")
def update_movie(movie_id: int, data: MovieData,
                 db: Session = Depends(get_db)):

    movie = db.get(Movie, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")

    movie.title = data.title
    movie.genres = data.genres

    db.commit()

    return {"message": "Movie updated successfully"}


# DELETE - usuwanie filmu
@app.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int, db: Session = Depends(get_db)):

    movie = db.get(Movie, movie_id)

    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")

    db.delete(movie)
    db.commit()

    return Response(status_code=204)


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


# POST - dodawanie linku
@app.post("/links", status_code=201)
def add_link(movie_id: int, data: LinkData,
             db: Session = Depends(get_db)):

    link = Link(
        movieId=movie_id,
        imdbId=data.imdbId,
        tmdbId=data.tmdbId
    )

    db.add(link)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Link already exists")

    return {"message": "Link added successfully"}


# READ ITEM - pobieranie jednego linku
@app.get("/links/{movie_id}")
def get_link(movie_id: int, db: Session = Depends(get_db)):

    link = db.get(Link, movie_id)

    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")

    return {
        "movieId": link.movieId,
        "imdbId": link.imdbId,
        "tmdbId": link.tmdbId
    }


# PUT - aktualizacja linku
@app.put("/links/{movie_id}")
def update_link(movie_id: int, data: LinkData,
                db: Session = Depends(get_db)):

    link = db.get(Link, movie_id)

    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")

    link.imdbId = data.imdbId
    link.tmdbId = data.tmdbId

    db.commit()

    return {"message": "Link updated successfully"}


# DELETE - usuwanie linku
@app.delete("/links/{movie_id}", status_code=204)
def delete_link(movie_id: int, db: Session = Depends(get_db)):

    link = db.get(Link, movie_id)

    if link is None:
        raise HTTPException(status_code=404, detail="Link not found")

    db.delete(link)
    db.commit()

    return Response(status_code=204)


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


# POST - dodawanie oceny
@app.post("/ratings", status_code=201)
def add_rating(user_id: int, movie_id: int, data: RatingData,
               db: Session = Depends(get_db)):

    rating = Rating(
        userId=user_id,
        movieId=movie_id,
        rating=data.rating,
        timestamp=data.timestamp
    )

    db.add(rating)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Rating already exists")

    return {"message": "Rating added successfully"}


# READ ITEM - pobieranie jednej oceny
@app.get("/ratings/{user_id}/{movie_id}")
def get_rating(user_id: int, movie_id: int,
               db: Session = Depends(get_db)):

    rating = db.get(Rating, (user_id, movie_id))

    if rating is None:
        raise HTTPException(status_code=404, detail="Rating not found")

    return {
        "userId": rating.userId,
        "movieId": rating.movieId,
        "rating": rating.rating,
        "timestamp": rating.timestamp
    }


# PUT - aktualizacja oceny
@app.put("/ratings/{user_id}/{movie_id}")
def update_rating(user_id: int, movie_id: int, data: RatingData,
                  db: Session = Depends(get_db)):

    rating = db.get(Rating, (user_id, movie_id))

    if rating is None:
        raise HTTPException(status_code=404, detail="Rating not found")

    rating.rating = data.rating
    rating.timestamp = data.timestamp

    db.commit()

    return {"message": "Rating updated successfully"}


# DELETE - usuwanie oceny
@app.delete("/ratings/{user_id}/{movie_id}", status_code=204)
def delete_rating(user_id: int, movie_id: int,
                  db: Session = Depends(get_db)):

    rating = db.get(Rating, (user_id, movie_id))

    if rating is None:
        raise HTTPException(status_code=404, detail="Rating not found")

    db.delete(rating)
    db.commit()

    return Response(status_code=204)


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


# POST - dodawanie tagu
@app.post("/tags", status_code=201)
def add_tag(user_id: int, movie_id: int, data: TagData,
            db: Session = Depends(get_db)):

    tag = Tag(
        userId=user_id,
        movieId=movie_id,
        tag=data.tag,
        timestamp=data.timestamp
    )

    db.add(tag)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Tag already exists")

    return {"message": "Tag added successfully"}


# READ ITEM - pobieranie jednego tagu
@app.get("/tags/{user_id}/{movie_id}/{tag}")
def get_tag(user_id: int, movie_id: int, tag: str,
            db: Session = Depends(get_db)):

    tag_item = db.get(Tag, (user_id, movie_id, tag))

    if tag_item is None:
        raise HTTPException(status_code=404, detail="Tag not found")

    return {
        "userId": tag_item.userId,
        "movieId": tag_item.movieId,
        "tag": tag_item.tag,
        "timestamp": tag_item.timestamp
    }


# PUT - aktualizacja tagu
@app.put("/tags/{user_id}/{movie_id}/{tag}")
def update_tag(user_id: int, movie_id: int, tag: str,
               data: TagData, db: Session = Depends(get_db)):

    tag_item = db.get(Tag, (user_id, movie_id, tag))

    if tag_item is None:
        raise HTTPException(status_code=404, detail="Tag not found")

    tag_item.tag = data.tag
    tag_item.timestamp = data.timestamp

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Tag already exists")

    return {"message": "Tag updated successfully"}


# DELETE - usuwanie tagu
@app.delete("/tags/{user_id}/{movie_id}/{tag}", status_code=204)
def delete_tag(user_id: int, movie_id: int, tag: str,
               db: Session = Depends(get_db)):

    tag_item = db.get(Tag, (user_id, movie_id, tag))

    if tag_item is None:
        raise HTTPException(status_code=404, detail="Tag not found")

    db.delete(tag_item)
    db.commit()

    return Response(status_code=204)
