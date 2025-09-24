from crewai import Task

class CustomTasks:
    def brain_storming(self, agent, field):
        return Task(
            description=f"Brainstorm real-world problems in the field of {field}",
            expected_output="At least 10 real-world problem statements in the field",
            agent=agent,
        )

    def tech_stack(self, agent):
        return Task(
            description="Find all combinations of tech stacks and required expertise levels for solving a given problem statement",
            expected_output="List of tech stacks with expertise level required for each",
            agent=agent,
        )

    def roadmap_planning(self, agent, skill_set):
        return Task(
            description=f"Plan a step-by-step roadmap to solve a problem using the given tech stack, tailored to the solver’s skill set: {skill_set}",
            expected_output="A clear, step-by-step roadmap for solving the problem based on the solver's skill set",
            agent=agent,
        )
