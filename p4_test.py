import unittest
from src.p4 import find_intersection

class TestListIntersection(unittest.TestCase):
    def test_standard_intersection(self):
        l1 = [4, 5, 2, 3, 1, 6]
        l2 = [8, 7, 6, 9, 4, 5]
       
        self.assertEqual(sorted(find_intersection(l1, l2)), [4, 5, 6])

    def test_no_intersection(self):
        self.assertEqual(find_intersection([1, 2, 3], [4, 5, 6]), [])

    def test_empty_lists(self):
        self.assertEqual(find_intersection([], [1, 2]), [])
        self.assertEqual(find_intersection([1, 2], []), [])

    def test_with_duplicates(self):
        
        l1 = [1, 2, 2, 3]
        l2 = [2, 2, 4]
        self.assertEqual(find_intersection(l1, l2), [2])

if __name__ == '__main__':
    unittest.main()