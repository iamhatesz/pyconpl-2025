from typing import Any

import pandas as pd
import streamlit as st
from data_access.db import (
    read_all_movies,
    read_all_recommendations,
    read_all_users,
)
from pydantic import BaseModel

st.set_page_config(page_title="MovieVerse", page_icon="🎬")


def _to_dict(obj: BaseModel) -> dict[str, Any]:
    return obj.model_dump() if hasattr(obj, "model_dump") else obj.dict()


users = read_all_users()
movies = read_all_movies()
recs = read_all_recommendations()

users_df = pd.DataFrame([_to_dict(u) for u in users])
movies_df = pd.DataFrame([_to_dict(m) for m in movies])
recs_df = pd.DataFrame([_to_dict(r) for r in recs])

if "id" not in recs_df.columns:
    recs_df.insert(0, "id", range(1, len(recs_df) + 1))

user_map = users_df.set_index("id")["name"].to_dict()
movie_map = movies_df.set_index("id")["title"].to_dict()

recs_enriched = recs_df.assign(
    user_name=recs_df["user_id"].map(user_map),
    movie_title=recs_df["movie_id"].map(movie_map),
)[["id", "user_id", "user_name", "movie_id", "movie_title"]]

st.title("Recommendations")

c1, c2 = st.columns(2)
c1.metric("Users", len(users_df))
c2.metric("Movies", len(movies_df))

st.divider()

st.subheader("Recommendations")
st.dataframe(recs_enriched, use_container_width=True)
