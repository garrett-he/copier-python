"""Custom Jinja2 extension providing version filtering utilities."""

from jinja2 import Environment
from jinja2.ext import Extension
from packaging.specifiers import InvalidSpecifier, SpecifierSet


def version_list(value: str, versions: list[str]) -> list[str]:
    """Filter a list of version strings by a PEP 440 specifier string."""
    return list(SpecifierSet(value).filter(versions))


def is_version_specifier(value: str) -> bool:
    """Check whether a string is a valid PEP 440 version specifier."""
    try:
        SpecifierSet(value)
    except InvalidSpecifier:
        return False
    return True


class VersionExtension(Extension):
    """Jinja2 extension registering the version filters."""

    def __init__(self, environment: Environment) -> None:
        """Register filters on the Jinja2 environment."""
        super().__init__(environment)
        environment.filters['version_list'] = version_list  # pyrefly: ignore[unsupported-operation]
        environment.filters['is_version_specifier'] = is_version_specifier  # pyrefly: ignore[unsupported-operation]
