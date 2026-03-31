import os
import requests
import json
from app.services.recommendation_service import get_general_recommendations

LLM_API_URL = os.getenv("LLM_API_URL", "https://api.groq.com/v1/chat/completions")
LLM_API_KEY = os.getenv("LLM_API_KEY", "your_api_key")

def generate_response(condition, risk_level):
    prompt = f"As a gynecologist, provide diet, yoga poses, and medication advice for {condition} with {risk_level} risk. Return JSON with keys diet, yoga, medication."

    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "mixtral-8x7b",
        "messages": [{"role": "user", "content": prompt}]
    }

    try:
        response = requests.post(LLM_API_URL, json=payload, headers=headers)
        content = response.json()["choices"][0]["message"]["content"]
        return json.loads(content)
    except Exception:
        # Fallback to static recommendations
        return get_general_recommendations(condition)
