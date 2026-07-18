# greetkit

A tiny greeting utility — my first repo built with Claude Code.

## Usage

```python
from greet import greeting

print(greeting("Robert"))  # -> "Hello, Robert!"
print(greeting(""))        # -> "Hello there!"
```

Greet several people at once with `greet_many`:

```python
from greet import greet_many

greet_many(["Ada", "Grace"])  # -> ["Hello, Ada!", "Hello, Grace!"]
```

## Running the tests

```bash
pip install pytest
python -m pytest
```
