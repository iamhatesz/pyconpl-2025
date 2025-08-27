# Modern Python monorepos

A talk for PyCon PL 2025.

## Examples to show

### Project structure

Run:
```shell
uv sync --all-packages
```

and:
```shell
uv sync --package=data-access
```

### Cross-package edits & parallel testing

Add to `src/libs/data-access/src/data_access/db.py`:
```python
def add_user(user: User) -> User:
    # Persisting the user in the database
    return user
```

Add to `src/apps/api/src/api/app.py`:
```python
@app.post("/users")
async def create_user(user: User) -> User:
    return add_user(user)
```

### Scoped CI

Add to `src/apps/api/src/api/app.py`:
```python
@app.get("/health")
async def health() -> str:
    return "OK"
```

### Dependency check

Add to `src/apps/api/src/api/app.py`:
```python
@app.get("/sum")
async def get_sum() -> int:
    return int(np.array([1, 2, 3]).sum())
```

Add to `src/apps/api/tests/test_app.py`:
```python
def test_get_sum_returns_results(client: TestClient) -> None:
    response = client.get("/sum")
    assert response.status_code == 200
    assert response.text == "6"
```

Add `numpy`.

Remove the new endpoint.