"""Integration tests for the generated tests package."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pytest_copie.plugin import Result


def test_tests_init_generated(copie_project: Result) -> None:
    """Test that the tests package mentions the generated package."""
    assert copie_project.project_dir is not None
    init_file = copie_project.project_dir / 'tests' / '__init__.py'
    assert init_file.is_file()
    assert copie_project.answers['project_package'] in init_file.read_text()
