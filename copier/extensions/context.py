"""Flatten the answers recorded by the fragment template into the context."""

from __future__ import annotations

import os
from configparser import ConfigParser
from pathlib import Path
from typing import Any, override

import yaml
from copier.errors import UserMessageError
from copier_template_extensions import ContextHook

SHARED_ANSWERS_FILE = Path('.copier') / 'answers_common.yml'
REQUIRED_KEYS = ('project_name', 'project_description', 'license_type', 'vcs_github_path')


def _get_git_user_info() -> tuple[str, str]:
    """Read git user name and email from the user level gitconfig files.

    Returns:
        Tuple of (name, email), both empty strings when nothing is configured.
    """
    parser = ConfigParser()
    parser.read([Path.home() / '.gitconfig', Path.home() / '.config' / 'git' / 'config'])
    name = os.environ.get('GIT_AUTHOR_NAME') or parser.get('user', 'name', fallback='')
    email = os.environ.get('GIT_AUTHOR_EMAIL') or parser.get('user', 'email', fallback='')
    return name, email


class ContextUpdater(ContextHook):
    """Expose the answers of copier-fragment-common as top level variables."""

    @override
    def hook(self, context: dict[str, Any]) -> None:
        """Read the shared answers file and use it as the lowest priority data."""
        conf = context.get('_copier_conf')
        # `_copier_conf` is copier's LazyDict, a MutableMapping but not a dict subclass.
        if conf is None or 'dst_path' not in conf:
            return
        path = Path(str(conf['dst_path'])) / SHARED_ANSWERS_FILE
        if not path.is_file():
            raise UserMessageError(
                f'{SHARED_ANSWERS_FILE.as_posix()} not found.\n'
                'Run `copier copy <copier-fragment-common> <dst>` before this template.'
            )
        data: dict[str, Any] = yaml.safe_load(path.read_text()) or {}
        missing = [key for key in REQUIRED_KEYS if key not in data]
        if missing:
            raise UserMessageError(f'{SHARED_ANSWERS_FILE.as_posix()} is missing: {", ".join(missing)}')
        for key, value in data.items():
            if not key.startswith('_'):
                context.setdefault(key, value)

        # Projects on Unlicense have no holder and email in the shared answers,
        # but `pyproject.toml` still needs them for its metadata.
        name, email = _get_git_user_info()
        context['license_holder'] = context.get('license_holder') or name
        context['license_email'] = context.get('license_email') or email
