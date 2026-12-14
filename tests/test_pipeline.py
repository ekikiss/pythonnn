import unittest
from recipescli.pipeline import CookingPipeline
from recipescli.factories import create_slicer, create_heater

class TestPipeline(unittest.TestCase):
    def test_process(self):
        ops = [create_slicer(5.0), create_heater(180)]
        p = CookingPipeline(ops)
        self.assertEqual(p.process(["курица"]),
                         ["курица_sliced_5.0mm_heated_180C"])
        self.assertEqual(len(p), 2)
        self.assertEqual(list(p), ops)

if __name__ == "__main__":
    unittest.main()
