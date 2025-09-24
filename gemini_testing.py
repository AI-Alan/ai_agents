import os
from dotenv import load_dotenv
import google.generativeai as genai  # ✅ Correct import

load_dotenv()

# Load your API key
api_key = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=api_key)

# Use the Gemini model
model = genai.GenerativeModel("gemini-2.5-flash")  # or "gemini-1.5-pro"

response = model.generate_content("Write a motivational quote about perseverance.")
print(response.text)
