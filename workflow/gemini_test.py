
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# =====================================
# 1. LOAD ENVIRONMENT VARIABLES
# =====================================

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


# =====================================
# 2. GET API KEY AND MODEL
# =====================================

api_key = os.getenv("GEMINI_API_KEY")

model_name = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)


# =====================================
# 3. CHECK API KEY
# =====================================

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )


# =====================================
# 4. CONNECT TO GEMINI
# =====================================

print("Connecting to Google Gemini...")

try:

    with genai.Client(api_key=api_key) as client:

        # Send a test question to Gemini
        response = client.models.generate_content(
            model=model_name,
            contents="Explain what Generative AI is in simple words."
        )

        # Display the response
        print("\n========== GEMINI RESPONSE ==========")

        print(response.text)

        print("\nGemini API connection successful!")

except Exception as error:

    print("\nGemini API connection failed.")

    print("Error:", error)
