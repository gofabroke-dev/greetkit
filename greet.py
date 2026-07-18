"""A tiny greeting utility."""

from typing import Iterable


def greeting(name: str) -> str:
    """Return a friendly greeting for ``name``.

    Leading and trailing whitespace is stripped. If ``name`` is empty
    (or only whitespace), a generic greeting is returned instead.
    """
    name = name.strip()
    if not name:
        return "Hello there!"
    return f"Hello, {name}!"


def greet_many(names: Iterable[str]) -> list[str]:
    """Return a greeting for each name in ``names``.

    Applies :func:`greeting` to every item, so the same whitespace and
    empty-name handling applies to each one.
    """
    return [greeting(name) for name in names]
