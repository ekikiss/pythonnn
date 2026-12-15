"""Профилирование через cProfile."""
import cProfile
import pstats
from io import StringIO
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from recipescli.factories import create_slicer, create_marinator, create_heater
from recipescli.pipeline import CookingPipeline

INGREDIENTS = ["помидорки", "курица", "картошка", "морковка"] * 250  # 1000 элементов

def run():
    ops = [
        create_slicer(5.0),
        create_marinator("соевый соус"),
        create_heater(180),
    ]
    pipeline = CookingPipeline(ops)
    return pipeline.process(INGREDIENTS)

if __name__ == "__main__":
    pr = cProfile.Profile()
    pr.enable()
    result = run()
    pr.disable()
    s = StringIO()
    ps = pstats.Stats(pr, stream=s).sort_stats("cumulative")
    ps.print_stats(20)
    print(s.getvalue())
    print(f"Результат: {len(result)} элементов")
