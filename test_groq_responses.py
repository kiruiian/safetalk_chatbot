import pytest
from unittest.mock import patch, MagicMock
from groq_responses import generate_gpt_response

@patch("groq_responses.requests.post")
def test_greeting_response(mock_post):
    
    response = generate_gpt_response("Hi there!", sender_id="Ian", greeted=False)
    assert "Halo Ian" in response
    assert "How are you feeling" in response

@patch("groq_responses.requests.post")
def test_critical_escalation(mock_post):
    
    response = generate_gpt_response("I want to disappear", sender_id="Ian", greeted=True)
    assert "You're not alone" in response
    assert "Befrienders Kenya" in response

@patch("groq_responses.requests.post")
def test_normal_emotion_response(mock_post):

    mock_reply = {
        "choices": [{
            "message": {
                "content": "I'm really glad you're feeling joyful today!"
            }
        }]
    }
    mock_post.return_value = MagicMock(status_code=200)
    mock_post.return_value.json.return_value = mock_reply

    response = generate_gpt_response("I'm feeling great!", sender_id="Ian", greeted=True)
    assert "joyful" in response
    assert "glad" in response

@patch("groq_responses.requests.post")
def test_take_care_suppression(mock_post):
    
    mock_reply = {
        "choices": [{
            "message": {
                "content": "You're doing great. Take care!"
            }
        }]
    }
    mock_post.return_value = MagicMock(status_code=200)
    mock_post.return_value.json.return_value = mock_reply

    response = generate_gpt_response("I'm just tired", sender_id="Ian", greeted=True)
    assert "take care" not in response.lower()
    assert "music" in response or "laugh" in response  # fallback message

@patch("groq_responses.requests.post")
def test_take_care_allowed_on_closure(mock_post):
   
    mock_reply = {
        "choices": [{
            "message": {
                "content": "You're doing great. Take care!"
            }
        }]
    }
    mock_post.return_value = MagicMock(status_code=200)
    mock_post.return_value.json.return_value = mock_reply

    response = generate_gpt_response("Bye for now", sender_id="Ian", greeted=True)
    assert "take care" in response.lower()