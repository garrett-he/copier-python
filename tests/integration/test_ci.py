"""Integration tests for the generated CI workflow."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

import yaml

if TYPE_CHECKING:
    from collections.abc import Callable

    from pytest_copie.plugin import Result


def _matrix(project_dir: Any) -> list[str]:
    workflow = yaml.safe_load((project_dir / '.github' / 'workflows' / 'ci.yml').read_text())
    return workflow['jobs']['ci']['strategy']['matrix']['python-version']


def test_ci_matrix_default(copie_project: Result) -> None:
    """Test that the default python version only keeps the recent interpreters."""
    assert copie_project.project_dir is not None
    assert _matrix(copie_project.project_dir) == ['3.12', '3.13', '3.14']


def test_ci_matrix_respects_python_version(copie_factory: Callable[..., Result]) -> None:
    """Test that a wider python version range expands the matrix."""
    result = copie_factory(python_version='>=3.10')
    assert result.project_dir is not None
    assert _matrix(result.project_dir) == ['3.10', '3.11', '3.12', '3.13', '3.14']
