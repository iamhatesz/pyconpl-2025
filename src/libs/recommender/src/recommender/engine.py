from typing import Protocol

import numpy as np
from data_access.db import read_all_movies
from data_models.recommendation import Recommendation
from data_models.user import User


class RecommenderEngine(Protocol):
    def __call__(self, user: User, count: int) -> list[Recommendation]: ...


def recommend(user: User, count: int) -> list[Recommendation]:
    movies = read_all_movies()
    movie_ids = np.random.choice(len(movies), size=count, replace=False)
    recommendations = [
        Recommendation(user_id=user.id, movie_id=movie_id) for movie_id in movie_ids
    ]
    return recommendations
