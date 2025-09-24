from playwright.sync_api import sync_playwright

profile_path = "/Users/amankumaryadav/playwright-chrome-profile"  # <-- Your real Chrome profile

with sync_playwright() as p:
    # Open with your real Chrome profile (OAuth works)
    context = p.chromium.launch_persistent_context(
        user_data_dir=profile_path,
        headless=False,
        args=["--start-maximized"]
    )
    page = context.pages[0] if context.pages else context.new_page()
    page.goto("https://stake.bet/casino/games/mines")

    # print(">>> Make sure you are logged in (Google + Stake)...")
    # input("Press Enter after verifying you're logged in...")

    # Save the login state (cookies + localStorage)
    context.storage_state(path="stake_login.json")
    print("✅ Login session saved to stake_login.json")

    context.close()
