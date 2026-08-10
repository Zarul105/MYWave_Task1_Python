import unittest
from src.p6 import find_max_occurrence_char

class TestMaxOccurrenceChar(unittest.TestCase):
    def test_standard_string(self):
        char, count = find_max_occurrence_char("Hello, world!")
        self.assertEqual(char, 'l')
        self.assertEqual(count, 3)

    def test_case_sensitivity(self):
        char, count = find_max_occurrence_char("AAAb")
        self.assertEqual(char, 'A')
        self.assertEqual(count, 3)

    def test_unicode_and_symbols(self):
        text = "你好，你好！world 🌟🌟🌟"
        char, count = find_max_occurrence_char(text)
        self.assertEqual(char, '🌟')
        self.assertEqual(count, 3)

    def test_empty_or_only_punctuation(self):
        char, count = find_max_occurrence_char("   ,.,!@#")
        self.assertIsNone(char)
        self.assertEqual(count, 0)

if __name__ == '__main__':
    unittest.main()