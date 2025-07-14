import os
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY") or "your-fallback-key"

def generate_gpt_response(user_input, sender_id="anonymous_user"):
    try:
        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        }

        # 🔍 Step 1: Adjust tone based on keywords
        lowered = user_input.lower()
        if any(word in lowered for word in ["sad", "depressed", "down", "hopeless"]):
            mood_prompt = (
                "The user seems to be feeling sad or low. "
                "Your reply should offer emotional support, validation, and encouragement."
            )
        elif any(word in lowered for word in ["anxious", "worried", "panic", "nervous"]):
            mood_prompt = (
                "The user seems anxious. Reassure them and suggest calm, grounded techniques or kind words."
            )
        elif any(word in lowered for word in ["happy", "grateful", "thankful"]):
            mood_prompt = (
                "The user seems positive. Reflect their energy and celebrate their progress or mindset."
            )
        else:
            mood_prompt = (
                "Respond with empathy, clarity, and emotional support suitable for youth in distress."
            )

        # 🤖 Step 2: Identity and tone
        system_prompt = (
            "You are **SafeTalk**, a friendly, culturally-aware mental wellness chatbot designed for Kenyan university students. "
            "You offer support for stress, anxiety, sadness, and emotional overwhelm. "
            "Be concise, caring, and youth-focused. Always respond kindly."
        )

        payload = {
            "model": "llama3-8b-8192",
            "messages": [
                {"role": "system", "content": system_prompt + "\n\n" + mood_prompt},
                {"role": "user", "content": user_input}
            ],
            "temperature": 0.7
        }

        response = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers=headers,
            json=payload
        )

        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"].strip()

    except Exception as e:
        print("❌ Groq API error:", type(e).__name__, "-", e)
        return "I'm here for you. Want to talk more about how you're feeling?"





