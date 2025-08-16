import unittest
from groq_responses import detect_emotion

class TestEmotionDetection(unittest.TestCase):

    def test_detect_sadness(self):
        input_text = "I feel hopeless and tired."
        expected_emotion = "sadness"
        result = detect_emotion(input_text)
        self.assertEqual(result, expected_emotion)

    def test_detect_joy(self):
        input_text = "I'm so happy and excited today!"
        expected_emotion = "joy"
        result = detect_emotion(input_text)
        self.assertEqual(result, expected_emotion)

    def test_empty_input(self):
        input_text = ""
        result = detect_emotion(input_text)
        self.assertIn(result, ["neutral", "unknown", "sadness"])  # Adjust based on your model's fallback

    def test_mixed_emotions(self):
        input_text = "I'm scared but also kind of excited."
        result = detect_emotion(input_text)
        self.assertIn(result, ["fear", "nervousness", "surprise", "joy"])  # Acceptable range

if __name__ == '__main__':
    unittest.main()