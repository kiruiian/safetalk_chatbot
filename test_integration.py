import pytest
from unittest.mock import patch, MagicMock
from groq_responses import preprocess, detect_emotion, is_critical_case, generate_gpt_response

@patch("groq_responses.requests.post")
def test_integration_critical_message(mock_post):
    # 🧪 Simulate Groq API reply
    mock_post.return_value = MagicMock(status_code=200)
    mock_post.return_value.json.return_value = {
        "choices": [{
            "message": {
                "content": "You're not alone. Please reach out to Befrienders Kenya."
            }
        }]
    }

    # 🧍 Simulated user input
    user_input = "I feel empty and want to disappear"
    sender_id = "Ian"

    # 🔍 Step 1: Preprocess
    cleaned = preprocess(user_input)
    assert isinstance(cleaned, str)
    assert "empty" in cleaned

    # 🧠 Step 2: Emotion detection
    emotion = detect_emotion(user_input)
    print(f"Detected emotion: {emotion}")  # Optional debug
    assert emotion in ["sadness", "hopelessness", "unknown", "disappointment"]  # ✅ This is the assert line

    # 🚨 Step 3: Escalation check
    assert is_critical_case(user_input, emotion) is True

    # 🤖 Step 4: Generate response
    response = generate_gpt_response(user_input, sender_id=sender_id, greeted=True)
    assert "You're not alone" in response
    assert "Befrienders Kenya" in response