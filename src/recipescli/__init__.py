"""recipescli – пакет для обработки ингредиентов."""
__version__ = "1.0.0"

from .factories import create_slicer, create_marinator, create_heater, create_pipeline
from .decorators import count_calls, log_calls, retry
from .analyzers import Recipe
from .pipeline import CookingPipeline
from .logger import setup_logging

__all__ = [
    "create_slicer", "create_marinator", "create_heater", "create_pipeline",
    "count_calls", "log_calls", "retry",
    "Recipe", "CookingPipeline", "setup_logging", "__version__",
]
