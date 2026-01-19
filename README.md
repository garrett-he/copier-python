# copier-python

A [Copier](https://copier.readthedocs.io) template that generates the Python
part of a project: `pyproject.toml`, `src`, `tests`, `justfile`, CI workflow
and the editor/git config files.

Repository level files are **not** generated here. `LICENSE`, `README.md`,
`.editorconfig`, `.gitattributes` and the git repository come from
[copier-fragment-common](https://github.com/garrett-he/copier-fragment-common),
so it has to be applied first and this template second.

## Usage

```bash
# 1. shared part: LICENSE, README.md, editorconfig, gitattributes, git init
copier copy --trust gh:garrett-he/copier-fragment-common my-app

# 2. python part: pyproject.toml, src, tests, CI, justfile
copier copy --trust gh:garrett-he/copier-python my-app
```

`gh:` is Copier's built-in alias for `https://github.com`. When the templates
are only available as local checkouts, pass the path instead:

```bash
copier copy --trust ../copier-fragment-common my-app
copier copy --trust ../copier-python my-app
```

`--trust` is required for local templates because they run Jinja extensions
from their own source tree.

## Requirements

- Copier 9 or later

- `copier-template-extensions`, installed next to Copier, for example:

  ```bash
  pipx inject copier copier-template-extensions
  ```

## Questions

The first step asks for the shared information and records it in
`.copier/answers_common.yml`. This template reads that file and only asks:

| Question | Description |
| --- | --- |
| `project_package` | Import name of the package, defaults to `project_name` with dashes replaced by underscores |
| `project_version` | Version of the project, must follow Semantic Versioning |
| `project_keywords` | Comma separated keywords |
| `python_version` | PEP 440 specifier, for example `>=3.12` |
| `with_cli` | Generate a Typer CLI, the `python -m` entry point and its tests |

Overriding a shared answer with `--data` is possible but not recommended: the
first step already wrote `README.md` and `LICENSE` with the original values.

## Shared answers

These keys are read from `.copier/answers_common.yml` and used in
`pyproject.toml`:

| Key | Used for |
| --- | --- |
| `project_name` | Project name and `project_package` default |
| `project_description` | Package docstring and project description |
| `license_type` | `project.license` |
| `license_holder`, `license_email` | `project.authors` and `project.maintainers` |
| `vcs_github_path` | `project.urls` |

Keys starting with `_`, such as `_commit` and `_src_path`, are ignored.

## Updating a generated project

Each template records its own answers, so they are updated separately:

```bash
# update the python part
uv run copier update

# update the shared part
uv run copier update --answers-file .copier/answers_common.yml
```

## License

Copyright (C) 2026 Garrett HE <garrett.he@outlook.com>

This project is licensed under the terms of the [MIT License](LICENSE).
