import unittest
from groq_responses import preprocess

class TestPreprocessing(unittest.TestCase):

    def test_basic_cleaning(self):
        input_text = "I'm feeling GREAT!!! 😊"
        expected_output = "feeling great"
        result = preprocess(input_text)
        self.assertEqual(result, expected_output)

    def test_stopword_removal(self):
        input_text = "I am very tired and exhausted"
        expected_output = "tired exhausted"
        result = preprocess(input_text)
        self.assertEqual(result, expected_output)

    def test_empty_input(self):
        input_text = ""
        result = preprocess(input_text)
        self.assertEqual(result, "")  # Graceful fallback

    def test_non_text_input(self):
        input_text = "1234567890 !@#$%^&*()"
        result = preprocess(input_text)
        self.assertEqual(result, "")  # Should return empty

    def test_mixed_case_and_punctuation(self):
        input_text = "HELLO there, friend! How's it going?"
        expected_output = "hello friend going"
        result = preprocess(input_text)
        self.assertEqual(result, expected_output)

if __name__ == '__main__':
    unittest.main()