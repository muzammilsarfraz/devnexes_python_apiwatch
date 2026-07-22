# Typing Strategy

## Purpose

Type hints improve code readability, maintainability, and help detect bugs before runtime.

## Rules

- All public functions must include type hints.
- Function parameters must be typed.
- Function return values must be typed.
- Complex data structures should use built-in generic types (e.g. `list[str]`, `dict[str, int]`) or typing aliases when appropriate.
- Optional values should use `Optional` or `T | None` (Python 3.11+).

## Example

```python
def load_config() -> dict:
    ...
```

```python
def check_api(url: str, timeout: int) -> bool:
    ...
```

## Verification

The project will use `mypy` to perform static type checking during development.