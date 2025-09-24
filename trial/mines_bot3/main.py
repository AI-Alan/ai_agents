from playwright.sync_api import sync_playwright
from pages.StakeMinesPage import MinesPage
import os


def  main():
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

        mines = MinesPage(page)

        for i in range(2,9):
             
            mines.start_new_game(bet_amount="0", mines_count=f"{i}")
            mines.click_tile(i)

            if mines.is_mine_hit():
                print("Mine hit! Ending game.")
            else:
                mines.cashout()

        

        # for i in range(1, 26):
        #     print(f"rond{i}")

        #     mines.start_new_game(bet_amount="0", mines_count="3")

        #     # Click some tiles
        #     mines.click_tile(i)

        #     if mines.is_mine_hit():
        #         print("Mine hit! Ending game.")
        #     else:
        #         mines.cashout()
            

        context.close()

if __name__ == "__main__":  
    main()
