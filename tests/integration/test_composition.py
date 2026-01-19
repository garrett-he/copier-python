"""Integration tests for the two step generation contract."""

from __future__ import annotations

import tomllib
from typing import TYPE_CHECKING, Any

import yaml

if TYPE_CHECKING:
    from pytest_copie.plugin import Result

SHARED_FILES = [
    'LICENSE',
    'README.md',
    '.editorconfig',
    '.gitattributes',
]
TEMPLATE_QUESTION_KEYS = {
    'project_package',
    'project_version',
    'project_keywords',
    'python_version',
    'with_cli',
}


def test_shared_answers_untouched(copie_project: Result, seeded_parent: Result) -> None:
    """Test that the answers of the first step are left as they are."""
    assert copie_project.project_dir is not None
    assert seeded_parent.project_dir is not None
    generated = yaml.safe_load((copie_project.project_dir / '.copier' / 'answers_common.yml').read_text())
    seeded = yaml.safe_load((seeded_parent.project_dir / '.copier' / 'answers_common.yml').read_text())
    assert generated == seeded


def test_own_answers_file(copie_project: Result) -> None:
    """Test that .copier/answers.yml only records the questions of this template."""
    assert copie_project.project_dir is not None
    answers = yaml.safe_load((copie_project.project_dir / '.copier' / 'answers.yml').read_text())
    keys = {key for key in answers if not key.startswith('_')}
    assert keys == TEMPLATE_QUESTION_KEYS


def test_shared_files_not_overwritten(copie_project: Result, seeded_parent: Result) -> None:
    """Test that the files owned by the first step survive the second step."""
    assert copie_project.project_dir is not None
    assert seeded_parent.project_dir is not None
    for filename in SHARED_FILES:
        generated = (copie_project.project_dir / filename).read_text()
        seeded = (seeded_parent.project_dir / filename).read_text()
        assert generated == seeded, f'{filename} was overwritten by the second step'


def test_shared_metadata_in_pyproject(copie_project: Result, shared_answers: dict[str, Any]) -> None:
    """Test that the metadata of the first step ends up in pyproject.toml."""
    assert copie_project.project_dir is not None
    data = tomllib.loads((copie_project.project_dir / 'pyproject.toml').read_text())
    project = data['project']
    assert project['license'] == {'text': shared_answers['license_type']}
    assert project['maintainers'][0]['name'] == shared_answers['license_holder']
    assert project['maintainers'][0]['email'] == shared_answers['license_email']
    assert shared_answers['vcs_github_path'] in project['urls']['Repository']
