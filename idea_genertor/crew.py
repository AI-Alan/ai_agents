from crewai import Crew
from agents import CustomAgents
from tasks import CustomTasks
import os
from dotenv import load_dotenv
import litellm

load_dotenv()
litellm.gemini_config = {"api_key": os.getenv("GEMINI_API_KEY")}

class CrewBuilder:
    def build(self, field, skill_set):
        agents = CustomAgents()
        tasks = CustomTasks()

        brainstormer = agents.brainstormer()
        tech_master = agents.tech_master()
        planner = agents.roadmap_planner()

        brain_storming = tasks.brain_storming(brainstormer, field=field)
        tech_stacking = tasks.tech_stack(tech_master)
        planning = tasks.roadmap_planning(planner, skill_set=skill_set)

        return Crew(
            agents=[brainstormer, tech_master, planner],
            tasks=[brain_storming, tech_stacking, planning],
            verbose=True,
        )
