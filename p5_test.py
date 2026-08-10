import unittest
from src.p5 import find_symmetric_difference

class TestListSymmetricDifference(unittest.TestCase):
    def test_standard_symmetric_difference(self):
        l1 = [4, 5, 2, 3, 1, 6]
        l2 = [8, 7, 6, 9, 4, 5]
        result = find_symmetric_difference(l1, l2)
        self.assertEqual(sorted(result), [1, 2, 3, 7, 8, 9])

    def test_no_difference(self):
        self.assertEqual(find_symmetric_difference([1, 2], [1, 2]), [])

    def test_completely_different(self):
        result = find_symmetric_difference([1, 2], [3, 4])
        self.assertEqual(sorted(result), [1, 2, 3, 4])

    def test_with_duplicates(self):
        l1 = [1, 2, 2, 3]
        l2 = [2, 3, 4, 4]
        result = find_symmetric_difference(l1, l2)
        self.assertEqual(sorted(result), [1, 4])

if __name__ == '__main__':
    unittest.main()