from crewai import Agent

class CustomAgents:
    def __init__(self):
        self.llm = "gemini/gemini-2.5-flash"

    def learner_agent(self) :
        return Agent(
            role="Learner",
            goal="Analyze past Minesweeper games and extract reusable patterns. Improve prompts for Navigator.",
            backstory="An AI researcher constantly improving Minesweeper strategies.",
            llm = self.llm

        )

    def navigator_agent(self):
        return Agent(
            role="Navigator",
            goal="Decide the next Minesweeper move using heuristics, patterns, and AI reasoning.",
            backstory="An AI Minesweeper expert that combines learned strategies with LLM reasoning.",
            llm = self.llm
        )


    def vision_agent(self):
        return Agent(
            role="Vision Specialist",
            goal="Extract Minesweeper grid from screenshots for gameplay analysis.",
            backstory="A visual interpreter for game boards.",
            llm = self.llm
        )   