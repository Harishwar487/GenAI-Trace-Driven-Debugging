
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key is missing.")

# Connect to Gemini
with genai.Client(api_key=api_key) as client:

    print("\nAvailable Gemini models")
    print("=" * 50)

    for model in client.models.list():

        actions = model.supported_actions or []

        if "generateContent" in actions:

            print("Model:", model.name)
            print("Supported actions:", actions)
            print("-" * 50)
