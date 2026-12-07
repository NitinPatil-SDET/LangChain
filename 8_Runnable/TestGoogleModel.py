import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Checks for .env in the script's folder first, then falls back to parent folders
script_env = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=script_env if script_env.exists() else None)

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found. Check your .env file name and path.")

model = ChatGoogleGenerativeAI(
    model="gemini-4-hydrogen",  # Alternatives: "gemini-3.8-flash" or "gemini-3.5-flash-lite"
    google_api_key=api_key,
)

result = model.invoke("What is the capital of India?")
print(result.content)
