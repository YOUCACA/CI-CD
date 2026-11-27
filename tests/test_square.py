import unittest
import square


class SquareTestCase(unittest.TestCase):
    """Unit-тесты функций area() и perimeter() модуля square.py."""

    def test_zero_area(self):
        self.assertEqual(square.area(0), 0)

    def test_one_area(self):
        self.assertEqual(square.area(1), 1)

    def test_int_area(self):
        self.assertEqual(square.area(5), 25)

    def test_float_area(self):
        self.assertAlmostEqual(square.area(2.5), 6.25)

    def test_big_area(self):
        self.assertEqual(square.area(10 ** 6), 10 ** 12)

    def test_zero_perimeter(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_int_perimeter(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_float_perimeter(self):
        self.assertAlmostEqual(square.perimeter(2.5), 10.0)

    def test_area_equals_perimeter_for_side_4(self):
        self.assertEqual(square.area(4), square.perimeter(4))
