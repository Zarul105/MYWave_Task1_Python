import unittest
from src.p9 import find_node_path

class TestNodePathExistence(unittest.TestCase):
    def setUp(self):
        self.graph = {
            'A': ['B'],
            'B': ['A', 'C', 'D', 'E'],
            'C': ['F'],
            'D': ['G'],
            'E': ['F'],
            'F': ['B', 'G'],
            'G': [],
            'H': []
        }

    def test_example_1(self):
        exists, path = find_node_path(self.graph, 'D', 'B')
        self.assertFalse(exists)
        self.assertEqual(path, [])

    def test_example_2(self):
        exists, path = find_node_path(self.graph, 'F', 'A')
        self.assertTrue(exists)
        self.assertEqual(path, ['F', 'B', 'A'])

    def test_example_3(self):
        exists, path = find_node_path(self.graph, 'G', 'C')
        self.assertFalse(exists)
        self.assertEqual(path, [])

    def test_example_4(self):
        exists, path = find_node_path(self.graph, 'E', 'D')
        self.assertTrue(exists)
        self.assertEqual(path, ['E', 'F', 'B', 'D'])

    def test_isolated_node(self):
        exists, path = find_node_path(self.graph, 'H', 'A')
        self.assertFalse(exists)
        
    def test_same_node(self):
        exists, path = find_node_path(self.graph, 'C', 'C')
        self.assertTrue(exists)
        self.assertEqual(path, ['C'])

if __name__ == '__main__':
    unittest.main()