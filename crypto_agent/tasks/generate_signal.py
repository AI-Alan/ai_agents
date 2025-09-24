from crewai import Task

class GenerateSignalTask:
    def __init__(self, agent, reasoning_summary: str):
        self.task = Task(
            description=(
                f"Based on this reasoning:\n{reasoning_summary}\n\n"
                "Generate a clear BUY, SELL, or HOLD signal with explanation."
            ),
            expected_output="One of [BUY | SELL | HOLD] and reasoning.",
            agent=agent
        )

    def get_task(self):
        return self.task
