class CookingPipeline:
    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, ingredients):
        current = list(ingredients)
        for operation in self._operations:
            current = operation(current)
            op_name = getattr(operation, "name", getattr(operation, "__name__", str(operation)))
            print(f"[STEP] {op_name} -> {current}")
        return current

    def __len__(self):  # колво опер
        return len(self._operations)

    def __iter__(self):  # делает обьект доступным для перебора в цикле
        return iter(self._operations)