from playwright.sync_api import sync_playwright
from pages.MinesPage import MinesPage  # import the class we just wrote
import time

def main():
    profile_path = "/Users/amankumaryadav/playwright-chrome-profile"  # ✅ your persistent profile folder
    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=profile_path,
            headless=False,
            args=["--start-maximized", "--disable-blink-features=AutomationControlled"],
            timeout=60000
        )
        page = context.pages[0] if context.pages else context.new_page()
        mines = MinesPage(page)

        # Start new game with small bet
        mines.start_new_game(bet_amount="0", mines_count="4")
        print("Initial Board:")
        mines.print_board()

        # Click a few tiles
        for tile in [15]:
            print(f"\nClicking tile {tile}...")
            mines.click_tile(tile)
            time.sleep(1)  # wait for animation
            mines.print_board()

        # Check neighbors of a tile
        test_tile = 13
        neighbors = mines.get_neighbors(test_tile)
        print(f"Neighbors of {test_tile}: {neighbors}")

        # Safe & mine tiles
        print("Safe tiles (idle):", mines.get_safe_tiles())
        print("Mine tiles (marked):", mines.get_mine_tiles())

        context.close()

if __name__ == "__main__":
    main()
