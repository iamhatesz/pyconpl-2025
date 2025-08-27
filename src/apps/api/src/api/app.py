from data_access.db import read_all_movies, read_all_users
from data_models.movie import Movie
from data_models.user import User
from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
async def health() -> str:
    return "OK"


@app.get("/users")
async def get_users() -> list[User]:
    return read_all_users()


@app.get("/movies")
async def get_movies() -> list[Movie]:
    return read_all_movies()
