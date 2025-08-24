import typer
from data_access.db import read_all_users
from recommender.engine import recommend

app = typer.Typer()


@app.command()
def regenerate_recommendations(count: int) -> None:
    for user in read_all_users():
        print(recommend(user=user, count=count))


if __name__ == "__main__":
    app()
