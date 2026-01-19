"""Integration tests for the optional CLI feature."""

from __future__ import annotations

import tomllib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Callable

    from pytest_copie.plugin import Result


def test_cli_generated(copie_factory: Callable[..., Result]) -> None:
    """Test that the CLI files are generated when `with_cli` is enabled."""
    result = copie_factory(with_cli=True)
    assert result.project_dir is not None
    package = result.answers['project_package']
    package_dir = result.project_dir / 'src' / package

    assert (package_dir / 'cli.py').is_file()
    assert (package_dir / '__main__.py').is_file()
    assert (result.project_dir / 'tests' / 'test_cli.py').is_file()

    data = tomllib.loads((result.project_dir / 'pyproject.toml').read_text())
    assert 'dist:' in (result.project_dir / 'justfile').read_text()
    assert data['project']['scripts']


def test_cli_skipped(copie_factory: Callable[..., Result]) -> None:
    """Test that the CLI files are absent when `with_cli` is disabled."""
    result = copie_factory(with_cli=False)
    assert result.project_dir is not None
    package = result.answers['project_package']
    package_dir = result.project_dir / 'src' / package

    assert not (package_dir / 'cli.py').exists()
    assert not (package_dir / '__main__.py').exists()
    assert not (result.project_dir / 'tests' / 'test_cli.py').exists()

    data = tomllib.loads((result.project_dir / 'pyproject.toml').read_text())
    project: dict[str, Any] = data['project']
    assert project['dependencies'] == []
    assert 'scripts' not in project
    assert 'dist:' not in (result.project_dir / 'justfile').read_text()
