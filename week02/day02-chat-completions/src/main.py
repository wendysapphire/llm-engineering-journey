import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")

client = OpenAI(api_key=API_KEY)

if API_KEY:
    print("✅ API key loaded successfully")
else:
    print("❌ API key not found")

client = OpenAI(api_key=API_KEY)