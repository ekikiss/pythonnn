"""Профилирование через timeit."""
import timeit
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from recipescli.factories import create_slicer, create_marinator, create_heater
from recipescli.pipeline import CookingPipeline

INGREDIENTS = ["помидорки", "курица", "картошка", "морковка"] * 250
ops = [create_slicer(5.0), create_marinator("соевый соус"), create_heater(180)]
pipeline = CookingPipeline(ops)

t = timeit.timeit(lambda: pipeline.process(INGREDIENTS), number=100)
print(f"100 вызовов pipeline.process: {t:.4f} сек")

t2 = timeit.timeit(lambda: create_slicer(5.0)(INGREDIENTS), number=1000)
print(f"1000 вызовов slicer: {t2:.4f} сек")

t3 = timeit.timeit(lambda: create_marinator("соевый соус")(INGREDIENTS), number=1000)
print(f"1000 вызовов marinator: {t3:.4f} сек")

t4 = timeit.timeit(lambda: create_heater(180)(INGREDIENTS), number=1000)
print(f"1000 вызовов heater: {t4:.4f} сек")
