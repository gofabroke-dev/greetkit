"""A tiny greeting utility."""


def greeting(name: str) -> str:
    """Return a friendly greeting for ``name``.

    Leading and trailing whitespace is stripped. If ``name`` is empty
    (or only whitespace), a generic greeting is returned instead.
    """
    name = name.strip()
    if not name:
        return "Hello there!"
    return f"Hello, {name}!"
