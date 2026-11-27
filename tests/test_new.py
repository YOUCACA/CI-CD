  GNU nano 9.2                                                                                                                   test_rectangle.py
import unittest
import rectangle


class NewTestCase(unittest.TestCase):

    def test_test(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)
