import unittest
from src.p2 import fizz_buzz, generate_fizzbuzz_sequence

class TestFizzBuzz(unittest.TestCase):
    def test_fizz(self):
        self.assertEqual(fizz_buzz(3), 'Fizz')
        self.assertEqual(fizz_buzz(9), 'Fizz')

    def test_buzz(self):
        self.assertEqual(fizz_buzz(5), 'Buzz')
        self.assertEqual(fizz_buzz(10), 'Buzz')

    def test_fizzbuzz(self):
        self.assertEqual(fizz_buzz(15), 'FizzBuzz')
        self.assertEqual(fizz_buzz(30), 'FizzBuzz')

    def test_normal_number(self):
        self.assertEqual(fizz_buzz(1), '1')
        self.assertEqual(fizz_buzz(2), '2')

    def test_sequence_output(self):
        seq = generate_fizzbuzz_sequence(15)
        expected = ['1', '2', 'Fizz', '4', 'Buzz', 'Fizz', '7', '8', 'Fizz', 'Buzz', '11', 'Fizz', '13', '14', 'FizzBuzz']
        self.assertEqual(seq, expected)

if __name__ == '__main__':
    unittest.main()