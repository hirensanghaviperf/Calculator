import unittest
# Import the functions from your calc.py file
from add import add, subtract

class TestCalculator(unittest.TestCase):

    # Test 1: Does addition work?
    def test_addition(self):
        self.assertEqual(add(21, 5), 26)
        self.assertEqual(add(-3, 1), -2)

    # Test 2: Does subtraction work?
    def test_subtraction(self):
        self.assertEqual(subtract(4, 5), -1)
        self.assertEqual(subtract(27,6),21)

if __name__ == '__main__':
    unittest.main()