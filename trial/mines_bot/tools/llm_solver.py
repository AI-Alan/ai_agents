# tools/llm_solver.py
from crewai.tools import tool
import json
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables (expects GEMINI_API_KEY in your .env)
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

@tool("mines_llm_solver")
def mines_llm_solver(board: dict, memory: list, prompt_override: str = None) -> dict:
    """
    Uses Gemini to determine the safest move in Minesweeper.
    """
    base_prompt = prompt_override or """
    You are an expert Minesweeper solver.
    Given the board (-1 = hidden, -9 = mine, 0-8 = numbers) and past experiences,
    return the safest move in JSON format: {"row": int, "col": int}.
    """
    
    prompt = f"""{base_prompt}
Current board: {json.dumps(board)}
Past experiences: {json.dumps(memory[-5:])}
ONLY respond in JSON like: {{"row": 1, "col": 2}}"""

    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)

        # Gemini responses can include explanation; ensure we parse valid JSON
        response_text = response.text.strip()
        start = response_text.find('{')
        end = response_text.rfind('}') + 1
        json_str = response_text[start:end]

        return json.loads(json_str)
    except Exception as e:
        print(f"[Gemini Error] {e}")
        return {}
