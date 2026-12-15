"""Request-scoped diagnostic events that carry labels and exception types only."""

from collections import deque
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
from functools import wraps
from traceback import walk_tb
from typing import ParamSpec, TypeVar

_steps: ContextVar[deque[str] | None] = ContextVar("diagnostic_footprints", default=None)
P = ParamSpec("P")
T = TypeVar("T")


@contextmanager
def capture(limit: int = 64) -> Iterator[deque[str]]:
    steps: deque[str] = deque(maxlen=limit)
    token = _steps.set(steps)
    try:
        yield steps
    finally:
        _steps.reset(token)


def footprint(label: str) -> None:
    steps = _steps.get()
    if steps is not None:
        steps.append(label)


def footprint_exception(label: str, error: Exception) -> None:
    if _steps.get() is None:
        return
    location = ""
    for frame, line in walk_tb(error.__traceback__):
        module = frame.f_globals.get("__name__", "")
        if isinstance(module, str) and module.startswith("app.") and module != __name__:
            location = f"@{module.removeprefix('app.')}.{frame.f_code.co_name}:{line}"
    footprint(f"{label}:error:{type(error).__name__}{location}")


def traced(function: Callable[P, T]) -> Callable[P, T]:
    name = f"{function.__module__.removeprefix('app.')}.{function.__qualname__}"

    @wraps(function)
    def wrapped(*args: P.args, **kwargs: P.kwargs) -> T:
        if _steps.get() is None:
            return function(*args, **kwargs)
        footprint(name)
        try:
            return function(*args, **kwargs)
        except Exception as exc:
            footprint_exception(name, exc)
            raise

    return wrapped
