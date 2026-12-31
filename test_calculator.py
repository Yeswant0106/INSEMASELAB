import unittest
from calculator import add


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 20), 30)

    def test_zero_and_negative(self):
        self.assertEqual(add(-4, 0), -4)
        self.assertEqual(add(-4, 4), 0)


if __name__ == "__main__":
    unittest.main()
