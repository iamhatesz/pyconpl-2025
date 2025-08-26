install:
	uv sync --all-packages

install-one:
	uv sync --package=$(package)

lock:
	uv lock

lint:
	uv run ruff format src scripts
	uv run ruff check --fix src scripts

sync-ci:
	uv run scripts/sync_ci.py