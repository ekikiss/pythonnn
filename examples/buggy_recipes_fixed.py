# -*- coding: utf-8 -*-
"""Исправленный скрипт для отладки.
Вариант: Closure_3 — «Кулинарный конвейер (Recipe Processor)».
"""
import functools

Ingredient = str
Operation = callable

def create_slicer(thickness):
    """Возвращает операцию, «нарезающую» каждый ингредиент."""
    def slicer(ingredients):
        return [f"{ing}_sliced_{thickness}mm" for ing in ingredients]
    slicer.__name__ = f"slicer({thickness}mm)"
    return slicer

def create_marinator(sauce):
    """Возвращает операцию, «маринующую» ВСЕ ингредиенты в соусе."""
    def marinator(ingredients):
        return [f"{ing}_in_{sauce}" for ing in ingredients]
    marinator.__name__ = f"marinator('{sauce}')"
    return marinator

def create_heater(temperature):
    """Возвращает операцию, «нагревающую» ингредиенты до температуры (C)."""
    def heater(ingredients):
        return [f"{ing}_heated_{temperature}C" for ing in ingredients]
    heater.__name__ = f"heater({temperature})"
    return heater

def create_pipeline(operations):
    """Возвращает функцию, применяющую ВСЕ операции последовательно."""
    def pipeline(ingredients):
        result = ingredients
        for op in operations:
            result = op(result)
        return result
    pipeline.__name__ = "pipeline"
    return pipeline

def log_calls(func):
    """Декоратор, логирующий вызовы функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"[LOG] {func.__name__}(args={args}, kwargs={kwargs}) -> {result}")
        return result
    return wrapper

def count_calls(func):
    """Декоратор, считающий количество вызовов функции."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def retry(times=3):
    """Декоратор с параметром: повторяет вызов до times раз при исключении."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"[RETRY] Попытка {attempt + 1}/{times} не удалась: {e}")
            raise last_exception
        return wrapper
    return decorator

class Recipe:
    """Класс-рецепт, хранящий список ингредиентов и историю операций."""

    def __init__(self, ingredients, history=None):
        self._ingredients = list(ingredients)
        self._history = list(history) if history else []

    def __call__(self, operation):
        self._ingredients = operation(self._ingredients)
        name = getattr(operation, '__name__', str(operation))
        self._history.append(name)

    def __len__(self):
        return len(self._ingredients)

    def __str__(self):
        preview = self._ingredients[:3]
        lines = [f"  - {ing}" for ing in preview]
        result = "Рецепт:\n" + "\n".join(lines)
        if len(self._ingredients) > 3:
            result += f"\n  ... и ещё {len(self._ingredients) - 3} ингредиентов"
        return result

    def history(self):
        return list(self._history)

    @property
    def ingredients(self):
        return list(self._ingredients)

class CookingPipeline:
    """Класс-конвейер, применяющий список операций к ингредиентам."""

    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, ingredients):
        current = list(ingredients)
        for op in self._operations:
            name = getattr(op, '__name__', str(op))
            current = op(current)
            print(f"[{name}] ингредиентов: {len(current)}")
        print(f"[FINAL] Итоговый результат: {len(current)} ингредиентов")
        return current

    def __len__(self):
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)

INGREDIENTS = ["курица", "лук", "морковь","картофель"]

if __name__ == "__main__":
    print("=" * 60)
    print("Тестирование исправленного скрипта (Closure_3)")
    print("=" * 60)
    slicer = create_slicer(2.0)
    result = slicer(["морковь"])
    print(f"\nТест 1: {result[0]}")
    marinator = create_marinator("соевый")
    result = marinator(INGREDIENTS)
    marinated_count = sum(1 for ing in result if "_in_соевый" in ing)
    print(f"Тест 2: промариновано {marinated_count} (ожидаем 4)")
    heater = create_heater(180)
    result = heater(["курица"])
    print(f"Тест 3: {result[0]}")
    pipeline = create_pipeline([
        create_slicer(2.0),
        create_marinator("соевый"),
        create_heater(180),
        create_slicer(5.0),
    ])
    result = pipeline(["морковь"])
    print(f"Тест 4: {result[0]}")
    recipe1 = Recipe(INGREDIENTS)
    recipe2 = Recipe(INGREDIENTS)
    recipe1(create_slicer(2.0))
    print(f"Тест 5: recipe1={recipe1.history()}, recipe2={recipe2.history()}")
    recipe = Recipe(INGREDIENTS)
    print(f"Тест 6:\n{recipe}")
    cooking_pipeline = CookingPipeline([create_heater(180)])
    result = cooking_pipeline.process(INGREDIENTS)
    print(f"Тест 7: {result} (тип: {type(result).__name__})")
