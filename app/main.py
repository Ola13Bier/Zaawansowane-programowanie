from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import User
from app.schemas import UserCreate, UserLogin
from app.auth import (
    hash_password,
    verify_password,
    create_access_token
)
from app.dependencies import get_current_user, require_admin

app = FastAPI()

Base.metadata.create_all(bind=engine)


@app.post("/login")
def login(data: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(
        User.username == data.username
    ).first()

    if not user or not verify_password(
        data.password,
        user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    token = create_access_token({
        "sub": user.username,
        "roles": user.roles
    })

    return {"access_token": token, "token_type": "bearer"}


@app.post("/users")
def create_user(
    data: UserCreate,
    db: Session = Depends(get_db),
    admin: dict = Depends(require_admin)
):
    existing = db.query(User).filter(
        User.username == data.username
    ).first()

    if existing:
        raise HTTPException(
            status_code=409,
            detail="User already exists"
        )

    # Nie pozwalamy administratorowi nadawać sobie
    # ani innym użytkownikom dowolnych uprawnień.
    if not set(data.roles).issubset({"ROLE_USER"}):
        raise HTTPException(
            status_code=403,
            detail="Cannot assign privileged roles"
        )

    user = User(
        username=data.username,
        password=hash_password(data.password),
        roles=data.roles
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "id": user.id,
        "username": user.username,
        "roles": user.roles
    }


@app.get("/user_details")
def user_details(user: dict = Depends(get_current_user)):
    return {
        "username": user["sub"],
        "roles": user["roles"]
    }


@app.get("/protected")
def protected(user: dict = Depends(get_current_user)):
    return {"message": "Authenticated successfully"}