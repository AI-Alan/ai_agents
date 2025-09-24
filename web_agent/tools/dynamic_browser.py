# tools/dynamic_browser.py
from crewai_tools import tool
from playwright.sync_api import sync_playwright
import json

@tool("dynamic_web_agent")
def dynamic_web_agent(url: str, goal: str, llm_decider, max_steps: int = 6) -> str:
    """
    Opens a webpage & dynamically navigates toward the goal using LLM decisions.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url)

        for step in range(max_steps):
            # Extract context
            dom_text = page.inner_text("body")[:3000]
            clickable = page.locator("a, button, input[type=submit]").all_text_contents()
            
            # Ask LLM for action
            action_prompt = f"""
            You are a browser agent. Goal: "{goal}".
            Step {step+1}.
            Visible text: {dom_text}
            Clickable elements: {clickable}
            What next?
            Respond ONLY in JSON:
            {{
              "action": "click/type/stop",
              "selector": "CSS selector or visible text",
              "value": "if typing"
            }}
            """
            action = json.loads(llm_decider(action_prompt))
            
            # Perform action
            if action["action"] == "click":
                page.click(action["selector"])
            elif action["action"] == "type":
                page.fill(action["selector"], action["value"])
            elif action["action"] == "stop":
                break
            
            page.wait_for_timeout(1000)  # wait for page update

        result = page.content()
        browser.close()
        return result