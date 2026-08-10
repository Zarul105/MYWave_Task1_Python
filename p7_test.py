import unittest
from src.p7 import find_square_root

class TestSquareRoot(unittest.TestCase):
    def test_perfect_squares(self):
        self.assertEqual(find_square_root(4), 2)
        self.assertEqual(find_square_root(9), 3)
        self.assertEqual(find_square_root(16), 4)
        self.assertEqual(find_square_root(25), 5)
        self.assertEqual(find_square_root(36), 6)
        self.assertEqual(find_square_root(100), 10)

    def test_edge_cases(self):
        self.assertEqual(find_square_root(0), 0)
        self.assertEqual(find_square_root(1), 1)

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            find_square_root(-9)

if __name__ == '__main__':
    unittest.main()