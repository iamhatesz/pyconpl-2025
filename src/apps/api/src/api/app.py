import numpy as np

from data_access.db import read_all_movies, read_all_users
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


@app.get("/sum")
async def get_sum() -> int:
    return int(np.array([1, 2, 3]).sum())