from crewai import Task

class AnalyzeMarketTask:
    def __init__(self, agent, market_data: str):
        self.task = Task(
            description=(
                f"Analyze the following crypto market data:\n\n{market_data}\n\n"
                "Identify trends, risks, and potential opportunities."
            ),
            expected_output="Clear reasoning with pros/cons and possible strategies.",
            agent=agent
        )

    def get_task(self):
        return self.task
