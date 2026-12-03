import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import add_numbers, subtract_numbers


class TestApplication(unittest.TestCase):

    def test_add_numbers(self):
        self.assertEqual(add_numbers(2, 3), 10)

    def test_subtract_numbers(self):
        self.assertEqual(subtract_numbers(5, 2), 3)


if __name__ == "__main__":
    unittest.main()
