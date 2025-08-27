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

build-image:
	docker buildx create --name pyconpl-2025 --use || docker buildx use pyconpl-2025
	docker buildx build --build-arg PACKAGE_NAME=$(package) -t pyconpl-2025-$(package) --load .