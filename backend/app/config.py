import os
import secrets
from dotenv import load_dotenv

# Load variables from .env file if present
load_dotenv()

class Config:
    # If SECRET_KEY exists in .env, use it; otherwise generate a secure random one
    SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)
    MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/menstrual_chatbot")
    LLM_API_URL = os.getenv("LLM_API_URL", "https://api.groq.com/v1/chat/completions")
    LLM_API_KEY = os.getenv("LLM_API_KEY")
