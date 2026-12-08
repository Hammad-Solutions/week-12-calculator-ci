import unittest

from calculator import add, multiply, subtract


class CalculatorTests(unittest.TestCase):
    def test_add_positive_numbers(self):
        self.assertEqual(add(4, 3), 7)

    def test_add_negative_number(self):
        self.assertEqual(add(-5, 2), -3)

    def test_subtract_positive_numbers(self):
        self.assertEqual(subtract(9, 4), 5)

    def test_subtract_larger_number(self):
        self.assertEqual(subtract(2, 8), -6)

    def test_multiply_positive_numbers(self):
        self.assertEqual(multiply(6, 7), 42)

    def test_multiply_by_zero(self):
        self.assertEqual(multiply(9, 0), 0)

    def test_multiply_zero_on_left(self):
        self.assertEqual(multiply(0, -7), 0)


if __name__ == "__main__":
    unittest.main()
