"""Класс-конвейер ЛР 8 с логированием шагов."""
import logging

logger = logging.getLogger("recipescli")

class CookingPipeline:
    """Класс-конвейер для последовательной обработки ингредиентов."""

    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, ingredients):
        current = list(ingredients)
        for operation in self._operations:
            current = operation(current)
            op_name = getattr(operation, "name", getattr(operation, "__name__", str(operation)))
            logger.debug(f"[STEP] {op_name} -> {current}")
        return current

    def __len__(self):
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)
