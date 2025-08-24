from data_access.db import read_all_movies, read_all_recommendations, read_all_users


def test_read_all_users_outputs_records() -> None:
    assert len(read_all_users()) > 0


def test_read_all_movies_outputs_records() -> None:
    assert len(read_all_movies()) > 0


def test_read_all_recommendations_outputs_records() -> None:
    assert len(read_all_recommendations()) > 0
