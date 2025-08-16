# Save as test_api.py
import os
import requests
from dotenv import load_dotenv
load_dotenv()
headers = {"Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}", "Content-Type": "application/json"}
payload = {"model": "llama3-8b-8192", "messages": [{"role": "user", "content": "Test"}]}
try:
    response = requests.post("https://api.groq.com/openai/v1/chat/completions", headers=headers, json=payload, timeout=10)
    response.raise_for_status()
    print("API response:", response.json()["choices"][0]["message"]["content"])
except Exception as e:
    print("API error:", e)