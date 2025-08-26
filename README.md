# Modern Python monorepos

A talk for PyCon PL 2025.

## Examples to show

### Project structure

Run:
```shell
make install
```

and:
```shell
make install-one package=data-access
```

### Cross-package edits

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

### Parallel testing

### Dependency check
