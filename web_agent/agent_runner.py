# agent_runner.py
from crewai import Agent, Crew
from tools.dynamic_browser import dynamic_web_agent
from llm_decider import openai_decider
from memory_manager import MemoryManager

memory = MemoryManager()

# Navigator: Figures out actions to take
navigator = Agent(
    role="Navigator",
    goal="Decide what actions to take to achieve the user's browsing goal",
    tools=[lambda url, goal: dynamic_web_agent(url, goal, llm_decider=openai_decider)]
)

# Reader: Extracts & summarizes data
reader = Agent(
    role="Reader",
    goal="Read and summarize the information collected from web pages"
)

# Extractor: Gets structured data
extractor = Agent(
    role="Extractor",
    goal="Extract key information (titles, prices, headlines, etc.) from pages"
)

crew = Crew(agents=[navigator, reader, extractor])