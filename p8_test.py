import unittest
from src.p8 import is_anagram

class TestAnagramChecker(unittest.TestCase):
    def test_example_1(self):
        self.assertTrue(is_anagram("listen", "silent"))

    def test_example_2(self):
        self.assertTrue(is_anagram("debit card", "Bad credit"))

    def test_example_3(self):
        self.assertFalse(is_anagram("hello", "bye"))

    def test_example_4(self):
        # Menggunakan "flustered" kerana "fluster" sebenarnya anagram kepada "restful"
        self.assertFalse(is_anagram("restful", "flustered"))

    def test_example_5(self):
        self.assertFalse(is_anagram("listen", "silentt"))

    def test_example_6(self):
        self.assertTrue(is_anagram("Conversation", "Voices, rant on"))

if __name__ == '__main__':
    unittest.main()