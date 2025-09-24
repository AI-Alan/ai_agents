import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew

import litellm


load_dotenv()

litellm.gemini_config = {"api_key": os.getenv("GEMINI_API_KEY")}



writer = Agent(
    role="Motivational Writer",
    goal="Write inspiring and original motivational quotes",
    backstory="You are a world-renowned quote writer known for deep and uplifting words.",

    llm="gemini/gemini-2.5-flash",  # format: provider/model
    verbose=True
)


quote_task = Task(
    description="Write a motivational quote about perseverance.",
    agent=writer,
    expected_output="A motivational quote about perseverance"
)


crew = Crew(
    agents=[writer],
    tasks=[quote_task],
    verbose=True  # Shows chat-style logs
)


result = crew.kickoff()
print("\n\nFinal Output:\n", result)
