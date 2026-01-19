"""Helpers to run a generated project end to end."""

from __future__ import annotations

import subprocess
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pathlib import Path

    from pytest_copie.plugin import Result

TIMEOUT = 600


def run(project_dir: Path, *args: str) -> subprocess.CompletedProcess[str]:
    """Run a command inside the generated project and fail on a non zero exit code."""
    result = subprocess.run(
        args,
        cwd=project_dir,
        capture_output=True,
        text=True,
        timeout=TIMEOUT,
        check=False,
    )
    assert result.returncode == 0, f'`{" ".join(args)}` failed:\n{result.stdout}\n{result.stderr}'
    return result


def prepare(result: Result) -> Path:
    """Install the dependencies of the generated project."""
    project_dir = result.project_dir
    assert project_dir is not None
    run(project_dir, 'uv', 'sync', '--extra', 'dev')
    return project_dir


def verify(project_dir: Path) -> None:
    """Run the checkers and the test suite of the generated project."""
    run(project_dir, 'uv', 'run', 'ruff', 'check', 'src', 'tests')
    run(project_dir, 'uv', 'run', 'ruff', 'format', '--check', 'src', 'tests')
    run(project_dir, 'uv', 'run', 'pytest')
