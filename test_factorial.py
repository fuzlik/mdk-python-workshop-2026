import unittest

from factorial import factorial


class FactorialTests(unittest.TestCase):
    def test_examples(self):
        for value, expected in [(0, 1), (1, 1), (5, 120)]:
            self.assertEqual(factorial(value), expected)

    def test_negative(self):
        with self.assertRaises(ValueError):
            factorial(-1)

    def test_fraction(self):
        with self.assertRaises(TypeError):
            factorial(2.5)
