from pydantic import BaseModel


class Recommendation(BaseModel):
    user_id: int
    movie_id: int
