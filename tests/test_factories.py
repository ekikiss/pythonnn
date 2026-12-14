import unittest
from recipescli.factories import create_slicer, create_marinator, create_heater, create_pipeline

class TestFactories(unittest.TestCase):
    def test_slicer(self):
        f = create_slicer(5.0)
        self.assertEqual(f(["помидорки", "курица"]),
                         ["помидорки_sliced_5.0mm", "курица_sliced_5.0mm"])

    def test_marinator(self):
        f = create_marinator("соевый соус")
        self.assertEqual(f(["курица"]), ["курица_in_соевый соус"])

    def test_heater(self):
        f = create_heater(180)
        self.assertEqual(f(["картошка"]), ["картошка_heated_180C"])

    def test_pipeline(self):
        ops = [create_slicer(5.0), create_marinator("соевый соус")]
        p = create_pipeline(ops)
        self.assertEqual(p(["морковка"]),
                         ["морковка_sliced_5.0mm_in_соевый соус"])

    def test_empty(self):
        f = create_slicer(2.0)
        self.assertEqual(f([]), [])

if __name__ == "__main__":
    unittest.main()
