from crewai import Agent

class CustomAgents:
    def __init__(self):
        self.llm = "gemini/gemini-2.5-flash"

    def brainstormer(self):
        return Agent(
            role="Brainstormer",
            goal="Provide real-world problem statements in a given field",
            backstory="Expert in brainstorming and creating problem statements in various fields",
            llm=self.llm,
            verbose=True,
        )

    def tech_master(self):
        return Agent(
            role="Tech Master",
            goal="Provide combinations of tech stacks and expertise levels for solving problems",
            backstory="Expert in identifying tech stacks and AI tools for problem solving",
            llm=self.llm,
            verbose=True,
        )

    def roadmap_planner(self):
        return Agent(
            role="Roadmap Planner",
            goal="Create a roadmap for solving problems based on tech stacks and solver skill sets",
            backstory="Expert in creating customized roadmaps for problem solving",
            llm=self.llm,
            verbose=True,
        )
