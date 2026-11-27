import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    """Unit-тесты функций area(a, h) и perimeter(a, b, c) модуля triangle.py."""

    # ---------- Площадь: основание и высота ----------
    def test_zero_base_area(self):
        self.assertEqual(triangle.area(0, 5), 0)

    def test_zero_height_area(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_int_area(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_float_area(self):
        self.assertAlmostEqual(triangle.area(2.5, 4), 5.0)

    def test_fractional_result_area(self):
        self.assertAlmostEqual(triangle.area(3, 5), 7.5)

    # ---------- Периметр: три стороны ----------
    def test_equilateral_perimeter(self):
        self.assertEqual(triangle.perimeter(5, 5, 5), 15)

    def test_egyptian_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_float_perimeter(self):
        self.assertAlmostEqual(triangle.perimeter(1.5, 2.5, 3.5), 7.5)

    def test_zero_perimeter(self):
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_order_independent_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), triangle.perimeter(5, 3, 4))
