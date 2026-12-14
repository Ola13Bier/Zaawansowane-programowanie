from model.models import Movie, Link, Rating, Tag


# GET /movies
def test_get_movies(client):
    response = client.get("/movies")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["movieId"] == 1


# GET /links
def test_get_links(client):
    response = client.get("/links")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["movieId"] == 1


# GET /ratings
def test_get_ratings(client):
    response = client.get("/ratings")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["userId"] == 1


# GET /tags
def test_get_tags(client):
    response = client.get("/tags")

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["tag"] == "funny"


# GET /movies/{movie_id}
def test_get_movie(client):
    response = client.get("/movies/1")

    assert response.status_code == 200
    assert response.json()["movieId"] == 1
    assert response.json()["title"] == "Test Movie"


# GET /links/{movie_id}
def test_get_link(client):
    response = client.get("/links/1")

    assert response.status_code == 200
    assert response.json()["movieId"] == 1
    assert response.json()["imdbId"] == "12345"


# GET /ratings/{user_id}/{movie_id}
def test_get_rating(client):
    response = client.get("/ratings/1/1")

    assert response.status_code == 200
    assert response.json()["userId"] == 1
    assert response.json()["rating"] == 4.5


# GET /tags/{user_id}/{movie_id}/{tag}
def test_get_tag(client):
    response = client.get("/tags/1/1/funny")

    assert response.status_code == 200
    assert response.json()["userId"] == 1
    assert response.json()["tag"] == "funny"


def test_get_movie_not_found(client):
    response = client.get("/movies/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Movie not found"


def test_get_link_not_found(client):
    response = client.get("/links/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Link not found"


def test_get_rating_not_found(client):
    response = client.get("/ratings/999/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Rating not found"


def test_get_tag_not_found(client):
    response = client.get("/tags/999/999/unknown")

    assert response.status_code == 404
    assert response.json()["detail"] == "Tag not found"


def test_add_movie(client, db_session):
    response = client.post(
        "/movies?movie_id=2",
        json={
            "title": "New Movie",
            "genres": "Action"
        }
    )

    assert response.status_code == 201

    movie = db_session.get(Movie, 2)

    assert movie is not None
    assert movie.title == "New Movie"
    assert movie.genres == "Action"


def test_add_link(client, db_session):
    response = client.post(
        "/links?movie_id=2",
        json={
            "imdbId": "11111",
            "tmdbId": "22222"
        }
    )

    assert response.status_code == 201

    link = db_session.get(Link, 2)

    assert link is not None
    assert link.imdbId == "11111"


def test_add_rating(client, db_session):
    response = client.post(
        "/ratings?user_id=2&movie_id=2",
        json={
            "rating": 5.0,
            "timestamp": 2000
        }
    )

    assert response.status_code == 201

    rating = db_session.get(Rating, (2, 2))

    assert rating is not None
    assert rating.rating == 5.0


def test_add_tag(client, db_session):
    response = client.post(
        "/tags?user_id=2&movie_id=2",
        json={
            "tag": "action",
            "timestamp": 2000
        }
    )

    assert response.status_code == 201

    tag = db_session.get(Tag, (2, 2, "action"))

    assert tag is not None
    assert tag.tag == "action"


def test_update_movie(client, db_session):
    response = client.put(
        "/movies/1",
        json={
            "title": "Updated Movie",
            "genres": "Drama"
        }
    )

    assert response.status_code == 200

    movie = db_session.get(Movie, 1)

    assert movie.title == "Updated Movie"
    assert movie.genres == "Drama"


def test_update_link(client, db_session):
    response = client.put(
        "/links/1",
        json={
            "imdbId": "99999",
            "tmdbId": "88888"
        }
    )

    assert response.status_code == 200

    link = db_session.get(Link, 1)

    assert link.imdbId == "99999"
    assert link.tmdbId == "88888"


def test_update_rating(client, db_session):
    response = client.put(
        "/ratings/1/1",
        json={
            "rating": 3.0,
            "timestamp": 3000
        }
    )

    assert response.status_code == 200

    rating = db_session.get(Rating, (1, 1))

    assert rating.rating == 3.0
    assert rating.timestamp == 3000


def test_update_tag(client, db_session):
    response = client.put(
        "/tags/1/1/funny",
        json={
            "tag": "comedy",
            "timestamp": 3000
        }
    )

    assert response.status_code == 200

    tag = db_session.get(Tag, (1, 1, "comedy"))

    assert tag is not None
    assert tag.timestamp == 3000


def test_delete_movie(client, db_session):
    response = client.delete("/movies/1")

    assert response.status_code == 204
    assert db_session.get(Movie, 1) is None


def test_delete_link(client, db_session):
    response = client.delete("/links/1")

    assert response.status_code == 204
    assert db_session.get(Link, 1) is None


def test_delete_rating(client, db_session):
    response = client.delete("/ratings/1/1")

    assert response.status_code == 204
    assert db_session.get(Rating, (1, 1)) is None


def test_delete_tag(client, db_session):
    response = client.delete("/tags/1/1/funny")

    assert response.status_code == 204
    assert db_session.get(Tag, (1, 1, "funny")) is None
