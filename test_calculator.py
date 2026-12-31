import unittest
from calculator import add


class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 20), 30)

    def test_zero_and_negative(self):
        self.assertEqual(add(-4, 0), -4)
        self.assertEqual(add(-4, 4), 0)


    def test_addition_is_commutative(self):
        for a, b in [(0, 0), (-9, -5), (10**40, 1), (1.25, 0.5)]:
            with self.subTest(a=a, b=b):
                self.assertEqual(add(a, b), a + b)
                self.assertEqual(add(a, b), add(b, a))


if __name__ == "__main__":
    unittest.main()
