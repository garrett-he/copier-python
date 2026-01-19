"""Integration tests for static file generation."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pytest_copie.plugin import Result

STATIC_FILES = [
    '.gitignore',
    '.pre-commit-config.yaml',
    'justfile',
]


def test_static_files_generated(copie_project: Result) -> None:
    """Test that the files owned by this template are generated."""
    assert copie_project.project_dir is not None
    for filename in STATIC_FILES:
        filepath = copie_project.project_dir / filename
        assert filepath.exists(), f'Static file {filename} not found'
        assert filepath.read_text().strip(), f'Static file {filename} is empty'
