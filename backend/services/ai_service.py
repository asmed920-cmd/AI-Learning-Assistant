
import os

from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Retrieve the API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def summarize_text(text):
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=f"Summarize this learning note clearly and briefly:\n\n{text}"
        )

        return response.text

    except Exception as error:
        print(f"Gemini API Error: {error}")
        raise
