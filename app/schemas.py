from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    password: str
    roles: list[str] = ["ROLE_USER"]


class UserLogin(BaseModel):
    username: str
    password: str