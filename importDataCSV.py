import pandas as pd

from data.database import SessionLocal
from model.models import Movie, Link, Rating, Tag


class CsvImporter:
    def __init__(self):
        self.session = SessionLocal()

    def import_movies(self):
        self.session.query(Movie).delete()

        df = pd.read_csv("csv/movies.csv")

        for _, row in df.iterrows():
            self.session.add(Movie(
                movieID=int(row["movieId"]),
                title=row["title"],
                genres=row["genres"]
            ))

        self.session.commit()

    def import_links(self):
        self.session.query(Link).delete()
        df = pd.read_csv("csv/links.csv")

        for _, row in df.iterrows():
            self.session.add(Link(
                movieId=int(row["movieId"]),
                imdbId=str(row["imdbId"]),
                tmdbId=str(row["tmdbId"])
            ))

        self.session.commit()

    def import_ratings(self):
        self.session.query(Rating).delete()
        df = pd.read_csv("csv/ratings.csv")

        for _, row in df.iterrows():
            self.session.add(Rating(
                userId=int(row["userId"]),
                movieId=int(row["movieId"]),
                rating=float(row["rating"]),
                timestamp=int(row["timestamp"])
            ))

        self.session.commit()

    def import_tags(self):
        self.session.query(Tag).delete()
        df = pd.read_csv("csv/tags.csv")

        for _, row in df.iterrows():
            self.session.add(Tag(
                userId=int(row["userId"]),
                movieId=int(row["movieId"]),
                tag=str(row["tag"]),
                timestamp=int(row["timestamp"])
            ))

        self.session.commit()

    def import_all(self):
        try:
            self.import_movies()
            self.import_links()
            self.import_ratings()
            self.import_tags()
        except Exception:
            self.session.rollback()
            raise
        finally:
            self.session.close()
