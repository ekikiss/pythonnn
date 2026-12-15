"""Декораторы ЛР 8: count_calls, log_calls, retry."""
import logging
from functools import wraps

logger = logging.getLogger("recipescli")

def count_calls(func):
    """Считает количество вызовов функции."""
    func
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    wrapper.name = getattr(func, "name", func.__name__)
    return wrapper

def log_calls(func):
    """Логирует вызов функции и результат через logger.debug."""
    func
    def wrapper(*args, **kwargs):
        op_name = getattr(func, "name", func.__name__)
        logger.debug(f"Вызов {op_name} с args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logger.debug(f"Результат {op_name}: {result}")
        return result
    wrapper.name = getattr(func, "name", func.__name__)
    return wrapper

def retry(times=3):
    """Повторяет функцию до times раз при исключении."""
    if times < 1:
        raise ValueError("times должно быть >= 1")

    def decorator(func):
        func
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_error = exc
                    logger.warning(f"Попытка {attempt}/{times} не удалась: {exc}")
            raise last_error
        wrapper.name = getattr(func, "name", func.__name__)
        return wrapper
    return decorator
