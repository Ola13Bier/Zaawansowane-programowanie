import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database import Base, get_db
from app.models import User
from app.auth import hash_password, create_access_token


SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)

    app.dependency_overrides[get_db] = override_get_db

    db = TestingSessionLocal()

    admin = User(
        username="admin",
        password=hash_password("admin123"),
        roles=["ROLE_ADMIN"]
    )

    normal_user = User(
        username="student",
        password=hash_password("student123"),
        roles=["ROLE_USER"]
    )

    db.add_all([admin, normal_user])
    db.commit()
    db.close()

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


def get_admin_token():
    return create_access_token({
        "sub": "admin",
        "roles": ["ROLE_ADMIN"]
    })


def get_user_token():
    return create_access_token({
        "sub": "student",
        "roles": ["ROLE_USER"]
    })


# LOGIN

def test_login_success(client):
    response = client.post(
        "/login",
        json={
            "username": "student",
            "password": "student123"
        }
    )

    assert response.status_code == 200
    assert "access_token" in response.json()
    assert response.json()["token_type"] == "bearer"


def test_login_wrong_password(client):
    response = client.post(
        "/login",
        json={
            "username": "student",
            "password": "wrong"
        }
    )

    assert response.status_code == 401


def test_login_nonexistent_user(client):
    response = client.post(
        "/login",
        json={
            "username": "unknown",
            "password": "password"
        }
    )

    assert response.status_code == 401


# USERS

def test_create_user_as_admin(client):
    response = client.post(
        "/users",
        json={
            "username": "newstudent",
            "password": "password123"
        },
        headers={
            "Authorization": f"Bearer {get_admin_token()}"
        }
    )

    assert response.status_code == 200
    assert response.json()["username"] == "newstudent"


def test_create_user_without_admin_role(client):
    response = client.post(
        "/users",
        json={
            "username": "newstudent",
            "password": "password123"
        },
        headers={
            "Authorization": f"Bearer {get_user_token()}"
        }
    )

    assert response.status_code == 403


def test_create_user_without_token(client):
    response = client.post(
        "/users",
        json={
            "username": "newstudent",
            "password": "password123"
        }
    )

    assert response.status_code == 403


# USER DETAILS

def test_user_details_success(client):
    response = client.get(
        "/user_details",
        headers={
            "Authorization": f"Bearer {get_user_token()}"
        }
    )

    assert response.status_code == 200
    assert response.json()["username"] == "student"
    assert response.json()["roles"] == ["ROLE_USER"]


def test_user_details_without_token(client):
    response = client.get("/user_details")

    assert response.status_code == 403


def test_user_details_invalid_token(client):
    response = client.get(
        "/user_details",
        headers={
            "Authorization": "Bearer invalid_token"
        }
    )

    assert response.status_code == 401