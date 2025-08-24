import pytest
from data_models.user import User
from recommender.engine import recommend


@pytest.fixture
def user() -> User:
    return User(id=1, name="Alice")


@pytest.mark.parametrize("count", [1, 3, 5])
def test_recommend_outputs_correct_recommendations_count(
    count: int, user: User
) -> None:
    results = recommend(user=user, count=count)
    assert len(results) == count
