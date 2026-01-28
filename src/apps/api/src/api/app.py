from data_access.db import add_user, read_all_movies, read_all_users
from data_models.movie import Movie
from data_models.user import User
from fastapi import FastAPI

app = FastAPI()


@app.get("/users")
async def get_users() -> list[User]:
    return read_all_users()


@app.get("/movies")
async def get_movies() -> list[Movie]:
    return read_all_movies()


@app.post("/users")
async def create_user(user: User) -> User:
    return add_user(user)
