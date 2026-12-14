import unittest
from recipescli.analyzers import Recipe
from recipescli.factories import create_slicer

class TestAnalyzer(unittest.TestCase):
    def test_call_and_len(self):
        r = Recipe(["помидорки", "курица"])
        self.assertEqual(len(r), 2)
        r(create_slicer(5.0))
        self.assertEqual(len(r), 2)
        self.assertEqual(r.history(), ["slice_5.0mm"])

    def test_str(self):
        r = Recipe(["помидорки"])
        self.assertIn("Recipe", str(r))

if __name__ == "__main__":
    unittest.main()
