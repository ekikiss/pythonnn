def count_calls(func):
    func
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    wrapper.name = getattr(func, "name", func.__name__)
    return wrapper

def log_calls(func):
    func
    def wrapper(*args, **kwargs):
        op_name = getattr(func, "name", func.__name__)
        print(f"[LOG] Вызов {op_name} с аргументами args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат {op_name}: {result}")
        return result
    wrapper.name = getattr(func, "name", func.__name__)
    return wrapper

def retry(times=3):  # колво попыток
    if times < 1:
        raise ValueError("times должно быть >= 1")
    def decorator(func):
        func  # обертка
        def wrapper(*args, **kwargs):
            last_error = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_error = exc
                    print(f"[RETRY] Попытка {attempt}/{times} не удалась: {exc}")
            raise last_error
        wrapper.name = getattr(func, "name", func.__name__)
        return wrapper
    return decorator