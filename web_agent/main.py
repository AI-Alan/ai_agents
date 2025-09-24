# main.py
from agent_runner import crew, memory

goal = "Go to https://news.ycombinator.com and find the top post title"

last_goal = memory.get("last_goal")
if last_goal != goal:
    memory.save("last_goal", goal)

result = crew.run(inputs={"url": "https://news.ycombinator.com", "goal": goal})
print("\n=== RESULT ===")
print(result)