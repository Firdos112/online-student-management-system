import unittest

from calculator import add


class CalculatorTests(unittest.TestCase):
    def test_adds_positive_numbers(self):
        self.assertEqual(add(2, 3), 5)

    def test_adds_negative_and_decimal_numbers(self):
        self.assertEqual(add(-2, 0.5), -1.5)

if __name__ == "__main__":
    unittest.main()
