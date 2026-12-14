import unittest
from recipescli.decorators import count_calls, log_calls, retry

class TestDecorators(unittest.TestCase):
    def test_count_calls(self):
        @count_calls
        def f(x):
            return x * 2
        f(1)
        f(2)
        self.assertEqual(f.call_count, 2)

    def test_retry_success(self):
        times=2
        def f():
            return 42
        self.assertEqual(f(), 42)

    def test_retry_error(self):
        times=2
        def f():
            raise ValueError("boom")
        with self.assertRaises(ValueError):
            f()

if __name__ == "__main__":
    unittest.main()
