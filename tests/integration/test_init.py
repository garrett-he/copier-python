"""Integration tests for the generated package."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from pytest_copie.plugin import Result


def test_package_generated(copie_project: Result, shared_answers: dict[str, Any]) -> None:
    """Test that the package module is generated with the shared metadata."""
    assert copie_project.project_dir is not None
    package = copie_project.answers['project_package']
    package_dir = copie_project.project_dir / 'src' / package

    init_file = package_dir / '__init__.py'
    assert init_file.is_file()
    content = init_file.read_text()
    assert shared_answers['project_description'] in content
    assert '__version__' in content
    assert 'PackageNotFoundError' in content

    assert (package_dir / 'py.typed').is_file()
