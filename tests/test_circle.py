import unittest
import circle


class CircleTestCase(unittest.TestCase):
    """Unit-тесты функций area() и perimeter() модуля circle.py."""

    # ---------- Площадь ----------
    def test_zero_radius_area(self):
        self.assertAlmostEqual(circle.area(0), 0.0)

    def test_unit_radius_area(self):
        self.assertAlmostEqual(circle.area(1), 3.141592653589793)

    def test_int_radius_area(self):
        self.assertAlmostEqual(circle.area(5), 78.53981633974483)

    def test_float_radius_area(self):
        self.assertAlmostEqual(circle.area(2.5), 19.634954084936208)

    def test_big_radius_area(self):
        self.assertAlmostEqual(circle.area(1000), 3141592.653589793, places=5)

    # ---------- Длина окружности ----------
    def test_zero_radius_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(0), 0.0)

    def test_unit_radius_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(1), 6.283185307179586)

    def test_int_radius_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 31.41592653589793)

    def test_float_radius_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(2.5), 15.707963267948966)
