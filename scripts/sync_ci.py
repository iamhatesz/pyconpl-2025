import json
import subprocess
import tomllib
from pathlib import Path
from typing import Any

import typer
import yaml
from loguru import logger


class InvalidPackage(Exception):
    pass


PROJECT_ROOT = Path(__file__).parents[1]
WORKFLOWS_ROOT = PROJECT_ROOT / ".github" / "workflows"


def generate_ci_job(
    root: Path,
    name: str,
    workspace_dep_paths: list[Path],
) -> dict[str, Any]:
    paths = [
        _relative_to_project_root(PROJECT_ROOT / "pyproject.toml"),
        _relative_to_project_root(WORKFLOWS_ROOT / f"test-{root.name}.yml"),
        _relative_to_project_root(root / "pyproject.toml"),
        _relative_to_project_root(root / "src" / "**"),
        _relative_to_project_root(root / "tests" / "**"),
    ]
    for workspace_dep_path in workspace_dep_paths:
        paths.extend(
            [
                _relative_to_project_root(workspace_dep_path / "pyproject.toml"),
                _relative_to_project_root(workspace_dep_path / "src" / "**"),
            ]
        )

    return {
        "name": name,
        "on": {
            "pull_request": {
                "paths": paths,
            }
        },
        "env": {
            "PACKAGE_ROOT": _relative_to_project_root(root),
            "PACKAGE_NAME": root.name,
        },
        "jobs": {
            "test": {
                "runs-on": "ubuntu-latest",
                "steps": [
                    {
                        "uses": "actions/checkout@v4",
                    },
                    {
                        "name": "Install uv",
                        "uses": "astral-sh/setup-uv@v5",
                        "with": {
                            "cache-dependency-glob": "${{env.PACKAGE_ROOT}}/pyproject.toml",
                            "cache-suffix": "${{env.PACKAGE_NAME}}-",
                            "enable-cache": "true",
                        },
                    },
                    {
                        "name": "Install Python",
                        "run": "uv python install",
                        "working-directory": "${{env.PACKAGE_ROOT}}",
                    },
                    {
                        "name": "Install the project",
                        "run": "uv sync --project ${PACKAGE_NAME} --all-extras --all-groups",
                        "working-directory": "${{env.PACKAGE_ROOT}}",
                    },
                    {
                        "name": "Dependency check",
                        "run": "uv run deptry .",
                        "working-directory": "${{env.PACKAGE_ROOT}}",
                    },
                    {
                        "name": "Run tests",
                        "run": "uv run pytest tests",
                        "working-directory": "${{env.PACKAGE_ROOT}}",
                    },
                ],
            }
        },
    }


def _relative_to_project_root(path: Path) -> str:
    return str(path.relative_to(PROJECT_ROOT))


app = typer.Typer()


@app.command()
def main() -> None:
    logger.debug("Syncing CI")

    pip_list_raw = subprocess.check_output(
        ["uv", "pip", "list", "--format", "json"], text=True, stderr=subprocess.DEVNULL
    )
    pip_list = json.loads(pip_list_raw)
    workspace_packages = {}
    for package in pip_list:
        if "editable_project_location" not in package:
            continue
        workspace_packages[package["name"]] = Path(package["editable_project_location"])

    src_root = PROJECT_ROOT / "src"
    src_cat_roots = [p for p in src_root.iterdir() if p.is_dir()]

    for src_cat_root in src_cat_roots:
        logger.debug(f"Syncing src category {src_cat_root}")

        package_roots = [p for p in src_cat_root.iterdir() if p.is_dir()]
        for package_root in package_roots:
            logger.debug(f"Syncing package {package_root}")
            pyproject_path = package_root / "pyproject.toml"
            if not pyproject_path.exists():
                raise InvalidPackage(f"Missing pyproject.toml in {package_root}")

            with pyproject_path.open("rb") as f:
                pyproject = tomllib.load(f)

            try:
                uv_sources = pyproject["tool"]["uv"]["sources"]
            except KeyError:
                uv_sources = {}

            workspace_deps = list(uv_sources.keys())
            workspace_dep_paths = [workspace_packages[dep] for dep in workspace_deps]

            job = generate_ci_job(
                root=package_root,
                name=f"ci-{package_root.name}",
                workspace_dep_paths=workspace_dep_paths,
            )

            with (WORKFLOWS_ROOT / f"test-{package_root.name}.yml").open("w") as f:
                yaml.safe_dump(job, f, sort_keys=False)


if __name__ == "__main__":
    app()
