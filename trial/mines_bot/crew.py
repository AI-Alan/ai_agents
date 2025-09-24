# crew_config.py
from crewai import Crew, Task
from agents import CustomAgents
from tools.llm_solver import mines_llm_solver
from tools.playwright_tools import get_board_state, click_tile
from memory_manager import MemoryManager
from pages.MinesPage import MinesPage


import os
from dotenv import load_dotenv
import litellm


load_dotenv()

litellm.gemini_config = {"api_key": os.getenv("GEMINI_API_KEY")}

memory = MemoryManager()

agents = CustomAgents()

learner_agent = agents.learner_agent()
navigator_agent = agents.navigator_agent()
vision_agent = agents.vision_agent()


# Task: Learn patterns
learn_patterns_task = Task(
    description="Analyze the last 20 games and extract reusable Minesweeper solving patterns.",
    agent=learner_agent,
    expected_output="A list of JSON rules for solving Minesweeper boards."
)

# Task: Improve Navigator's prompt
improve_prompt_task = Task(
    description="Rewrite the Navigator's LLM prompt based on recent game history to reduce mistakes.",
    agent=learner_agent,
    expected_output="An improved prompt for Navigator's decision-making."
)

# Task: Decide next move
decide_move_task = Task(
    description="Analyze the current board state and past memory to decide the next move.",
    agent=navigator_agent,
    tools=[mines_llm_solver],
    expected_output="JSON with the next move: {'row': int, 'col': int}"
)

# Task: Extract board from vision if HTML fails
vision_task = Task(
    description="Extract the Minesweeper board from a screenshot if HTML scraping fails.",
    agent=vision_agent,
    expected_output="JSON board state with tiles and values."
)

# Crew setup
minesweeper_crew = Crew(
    agents=[learner_agent, vision_agent, navigator_agent],
    tasks=[learn_patterns_task, improve_prompt_task, vision_task, decide_move_task]
)
