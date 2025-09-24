import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("GEMINI_API_KEY")
API_PROVIDER = "google"   # could be switched later
DEFAULT_MODEL = "gemini/gemini-2.5-flash"


