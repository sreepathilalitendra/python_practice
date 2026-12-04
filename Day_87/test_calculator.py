
import unittest


def square(number):
    return number * number


def is_even(number):
    return number % 2 == 0


class TestFunctions(unittest.TestCase):

    def test_square(self):
        self.assertEqual(square(5), 25)

    def test_even_number(self):
        self.assertTrue(is_even(8))

    def test_odd_number(self):
        self.assertFalse(is_even(7))


if __name__ == "__main__":
    unittest.main()
