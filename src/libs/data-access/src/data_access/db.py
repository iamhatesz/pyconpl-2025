from data_models.movie import Movie
from data_models.recommendation import Recommendation
from data_models.user import User


def read_all_users() -> list[User]:
    return [
        User(id=1, name="Alice"),
        User(id=2, name="Bob"),
        User(id=3, name="Charlie"),
        User(id=4, name="Diana"),
        User(id=5, name="Ethan"),
    ]


def read_all_movies() -> list[Movie]:
    return [
        Movie(id=1, title="The Matrix", year=1999),
        Movie(id=2, title="Inception", year=2010),
        Movie(id=3, title="Interstellar", year=2014),
        Movie(id=4, title="The Godfather", year=1972),
        Movie(id=5, title="Pulp Fiction", year=1994),
        Movie(id=6, title="The Dark Knight", year=2008),
        Movie(id=7, title="Fight Club", year=1999),
        Movie(id=8, title="Forrest Gump", year=1994),
        Movie(id=9, title="The Shawshank Redemption", year=1994),
        Movie(
            id=10, title="The Lord of the Rings: The Fellowship of the Ring", year=2001
        ),
    ]


def read_all_recommendations() -> list[Recommendation]:
    return [
        Recommendation(user_id=1, movie_id=2),  # Alice → Inception
        Recommendation(user_id=1, movie_id=6),  # Alice → The Dark Knight
        Recommendation(user_id=2, movie_id=1),  # Bob → The Matrix
        Recommendation(user_id=2, movie_id=3),  # Bob → Interstellar
        Recommendation(user_id=3, movie_id=5),  # Charlie → Pulp Fiction
        Recommendation(user_id=3, movie_id=7),  # Charlie → Fight Club
        Recommendation(user_id=4, movie_id=8),  # Diana → Forrest Gump
        Recommendation(user_id=4, movie_id=9),  # Diana → Shawshank
        Recommendation(user_id=5, movie_id=4),  # Ethan → The Godfather
        Recommendation(user_id=5, movie_id=10),  # Ethan → LOTR
    ]


def add_user(user: User) -> User:
    # Persisting the user in the database
    return user
