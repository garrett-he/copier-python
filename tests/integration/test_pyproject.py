"""Integration tests for the generated pyproject.toml."""

from __future__ import annotations

import tomllib
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from pytest_copie.plugin import Result


def test_pyproject_generated(copie_project: Result, shared_answers: dict[str, Any]) -> None:
    """Test that pyproject.toml carries the answers of both steps."""
    assert copie_project.project_dir is not None
    data = tomllib.loads((copie_project.project_dir / 'pyproject.toml').read_text())
    project = data['project']
    answers = copie_project.answers
    package = answers['project_package']

    assert project['name'] == shared_answers['project_name']
    assert project['version'] == answers['project_version']
    assert project['description'] == shared_answers['project_description']
    assert project['keywords'] == [word.strip() for word in answers['project_keywords'].split(',')]
    assert project['license'] == {'text': shared_answers['license_type']}
    assert project['requires-python'] == answers['python_version']

    for field in ('maintainers', 'authors'):
        assert project[field] == [{'name': shared_answers['license_holder'], 'email': shared_answers['license_email']}]

    urls = project['urls']
    assert urls['Homepage'] == f'https://github.com/{shared_answers["vcs_github_path"]}'
    assert urls['Issues'] == f'https://github.com/{shared_answers["vcs_github_path"]}/issues'
    assert urls['Repository'] == f'https://github.com/{shared_answers["vcs_github_path"]}.git'

    assert data['tool']['hatch']['build']['targets']['wheel']['packages'] == [f'src/{package}']
    assert data['tool']['pytest']['ini_options']['addopts'].split()[:1] == ['-ra']
    assert f'--cov={package}' in data['tool']['pytest']['ini_options']['addopts']
    assert data['tool']['coverage']['run']['source'] == [package]

    assert 'typer>=0.29.3' in project['dependencies']
    assert project['scripts'] == {shared_answers['project_name']: f'{package}.cli:app'}
