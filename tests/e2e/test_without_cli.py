"""End to end test of a generated project without the CLI feature."""

from __future__ import annotations

from typing import TYPE_CHECKING

from ._helpers import prepare, verify

if TYPE_CHECKING:
    from collections.abc import Callable

    from pytest_copie.plugin import Result


def test_generated_project_without_cli(copie_factory: Callable[..., Result]) -> None:
    """The generated project installs and passes its own checks and tests."""
    project_dir = prepare(copie_factory(with_cli=False))
    verify(project_dir)
