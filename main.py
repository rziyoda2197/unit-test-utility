import unittest

def is_palindrome(s):
    s = ''.join(c for c in s if c.isalnum()).lower()
    return s == s[::-1]

class TestPalindromeFunction(unittest.TestCase):
    def test_empty_string(self):
        self.assertTrue(is_palindrome(""))

    def test_single_character(self):
        self.assertTrue(is_palindrome("a"))

    def test_palindrome(self):
        self.assertTrue(is_palindrome("radar"))

    def test_not_palindrome(self):
        self.assertFalse(is_palindrome("hello"))

    def test_palindrome_with_spaces(self):
        self.assertTrue(is_palindrome("a man a plan a canal panama"))

    def test_palindrome_with_punctuation(self):
        self.assertTrue(is_palindrome("Able was I ere I saw Elba"))

    def test_not_palindrome_with_punctuation(self):
        self.assertFalse(is_palindrome("Hello world!"))

if __name__ == '__main__':
    unittest.main()
