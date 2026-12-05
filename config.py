
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent

load_dotenv(BASE_DIR / ".env", override=True)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()

MODEL_ID = "gemini-3.5-flash-lite"

if not GEMINI_API_KEY:
    raise ValueError(
        "Gemini API key missing. Check your .env file."
    )

