from playwright.sync_api import sync_playwright
import os

def run_browser():
    profile_path = "/Users/amankumaryadav/playwright-automation-chrome-profile"
    os.makedirs(profile_path, exist_ok=True)

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=profile_path,
            headless=False,
            channel="chrome",
            args=[
                "--start-maximized",
                "--disable-blink-features=AutomationControlled",
                "--disable-dev-shm-usage",
                "--disable-background-networking",
                "--disable-renderer-backgrounding",
                "--disable-background-timer-throttling",
                "--no-default-browser-check",
                "--no-first-run",
            ]
        )

        page = context.pages[0] if context.pages else context.new_page()
        page.goto("https://www.google.com")
        input("👉 Check if you're logged in. Press Enter to exit.")
        context.close()

run_browser()
