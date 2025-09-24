import random
from playwright.sync_api import sync_playwright, TimeoutError
from pages.MinesPage import MinesPage

def test_mines(rounds=5, clicks_per_round=3):
    profile_path = "/Users/amankumaryadav/playwright-chrome-profile"
    success_count = 0

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
                user_data_dir=profile_path,
                headless=False,
                args=["--start-maximized", "--disable-blink-features=AutomationControlled"],
                timeout=60000  # Increase timeout for context creation
            )
        page = context.pages[0] if context.pages else context.new_page()
        mines = MinesPage(page)

        def wait_for_tiles():
            try:
                page.wait_for_selector(".tile", timeout=5000)
                print("Tiles loaded.")
                return True
            except TimeoutError:
                print("❌ Tiles did NOT load!")
                return False

        for round_no in range(1, rounds + 1):
            print(f"\n--- Round {round_no} ---")
            try:
                # Start new game
                mines.start_new_game(bet_amount="0", mines_count=f"{round}")

                # Wait for tiles
                if not wait_for_tiles():
                    print("Skipping round due to missing tiles.")
                    continue

                round_success = True
                for click_num in range(clicks_per_round):
                    safe_tiles = mines.get_safe_tiles()
                    if not safe_tiles:
                        print("No safe tiles available.")
                        round_success = False
                        break

                    choice = random.choice(safe_tiles)
                    print(f"Clicking tile {choice} (click {click_num + 1})")
                    try:
                        mines.click_tile(choice)
                        page.wait_for_timeout(800)  # Allow tile to update
                    except Exception as e:
                        print(f"❌ Failed to click tile {choice}: {e}")
                        round_success = False
                        break

                    # Check if we hit a mine (tile.mine appears)
                    mine_tiles = mines.get_mine_tiles()
                    if mine_tiles:
                        print(f"💥 Mine hit! Mines at positions: {mine_tiles}")
                        round_success = False
                        break

                if round_success:
                    try:
                        mines.cashout()
                        print("Cashout successful! Profit:", mines.get_profit())
                        success_count += 1
                    except Exception as e:
                        print(f"❌ Failed to cashout: {e}")
                else:
                    print("Lost this round (mine or error). Moving to next round.")

            except Exception as e:
                print(f"❌ Error in round {round_no}: {e}")
                # Continue to next round no matter what

        print(f"\nSimulation complete: {success_count}/{rounds} successful cashouts.")
        context.close()

test_mines()
