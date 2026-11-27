import unittest
import rectangle


class RectangleTestCase(unittest.TestCase):
    """Unit-тесты функций area() и perimeter() модуля rectangle.py."""

    def test_zero_mul(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_rectangle_mul(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_float_mul(self):
        self.assertAlmostEqual(rectangle.area(2.5, 4), 10.0)

    def test_commutative_mul(self):
        self.assertEqual(rectangle.area(3, 7), rectangle.area(7, 3))

    def test_zero_perimeter(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_square_perimeter(self):
        self.assertEqual(rectangle.perimeter(10, 10), 40)

    def test_rectangle_perimeter(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_float_perimeter(self):
        self.assertAlmostEqual(rectangle.perimeter(2.5, 4), 13.0)

    def test_one_side_zero_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 0), 10)
