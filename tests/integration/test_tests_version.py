"""Integration tests for the generated version test."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pytest_copie.plugin import Result


def test_tests_version_generated(copie_project: Result) -> None:
    """Test that tests/test_version.py imports the generated package."""
    assert copie_project.project_dir is not None
    test_file = copie_project.project_dir / 'tests' / 'test_version.py'
    assert test_file.is_file()
    content = test_file.read_text()
    package = copie_project.answers['project_package']
    assert f'import {package}' in content
    assert 'PackageNotFoundError' in content
