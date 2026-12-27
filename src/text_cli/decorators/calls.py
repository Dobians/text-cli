import logging
from collections.abc import Callable
from functools import wraps
from typing import Any


def log_calls(func: Callable) -> Callable:
    """Записывает вызов функции и её результат."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logging.info("Вызов %s: %s, %s", func.__name__, args, kwargs)
        result = func(*args, **kwargs)
        logging.info("Результат: %s", result)
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Считает вызовы функции."""
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторяет вызов при ошибке."""
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
            raise ValueError("Нужна хотя бы одна попытка")

        return wrapper

    return decorator
