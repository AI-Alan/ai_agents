from crewai import Agent
import os
from dotenv import load_dotenv
import litellm

load_dotenv()


litellm.gemini_config = {"api_key": os.getenv("GEMINI_API_KEY")}

class ReasoningAgent:
    def __init__(self):
        self.agent = Agent(
            role="Crypto Reasoning Agent",
            goal="Analyze market news, charts, and indicators to propose reasoning-based insights.",
            backstory=(
                "An advanced crypto reasoning agent trained to interpret data, "
                "generate hypotheses, and assist in decision-making."
            ),
            llm="gemini/gemini-2.5-pro",   # ✅ correct param
            verbose=False
        )

    def get_agent(self):
        return self.agent
