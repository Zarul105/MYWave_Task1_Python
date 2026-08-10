import unittest
from src.p3 import fibonacci_recursive, generate_fibonacci_sequence

class TestFibonacci(unittest.TestCase):
    def test_fibonacci_recursive_base_cases(self):
        self.assertEqual(fibonacci_recursive(0), 0)
        self.assertEqual(fibonacci_recursive(1), 1)

    def test_fibonacci_recursive_higher_cases(self):
        self.assertEqual(fibonacci_recursive(5), 5)
        self.assertEqual(fibonacci_recursive(9), 34)

    def test_generate_sequence_empty(self):
        self.assertEqual(generate_fibonacci_sequence(0), [])
        self.assertEqual(generate_fibonacci_sequence(-5), [])

    def test_generate_sequence_correctness(self):
        expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
        self.assertEqual(generate_fibonacci_sequence(10), expected)

if __name__ == '__main__':
    unittest.main()