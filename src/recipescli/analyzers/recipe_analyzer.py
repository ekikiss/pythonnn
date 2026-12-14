class Recipe:
    def __init__(self, ingredients):
        self._ingredients = list(ingredients)
        self._history = []

    def __call__(self, operation):
        self._ingredients = operation(self._ingredients)
        self._history.append(getattr(operation, "name", getattr(operation, "__name__", str(operation))))
        return self._ingredients

    def __len__(self):
        return len(self._ingredients)

    def __str__(self):
        preview = self._ingredients[:3]
        return f"Recipe(ингредиентов: {len(self._ingredients)}, первые 3: {preview})"

    def history(self):
        return list(self._history)