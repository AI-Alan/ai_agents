class MinesPage:
    def __init__(self, page):
        self.page = page
        print("Navigating to Mines game page...")
        self.page.goto("https://stake.bet/casino/games/mines")
        self.page.wait_for_selector('[data-testid="input-game-amount"]', timeout=10000)
        print("Page loaded successfully.")
        self.bet_amount = "0"

    # --- Game controls ---
    def start_new_game(self, bet_amount="0", mines_count="3"):
        self.bet_amount = bet_amount

        print("Waiting for bet amount input to be ready...")
        self.page.wait_for_function(
            """() => {
                const input = document.querySelector('[data-testid="input-game-amount"]');
                return input && !input.disabled && !input.readOnly && input.offsetParent !== null;
            }""",
            timeout=5000
        )
        print("Input is ready. Filling bet amount:", bet_amount)

        bet_input = self.page.get_by_test_id("input-game-amount")
        bet_input.fill(bet_amount)
        print("Bet amount filled.")

        print("Selecting mines count:", mines_count)
        mines_dropdown = self.page.get_by_test_id("mines-count")
        mines_dropdown.wait_for(state="visible", timeout=5000)
        mines_dropdown.select_option(mines_count)
        print("Mines count selected.")

        print("Clicking Bet button to start game...")
        self.page.get_by_test_id("bet-button").click()
        print("Game started.")

    def cashout(self):
        print("Attempting to cashout...")
        self.page.get_by_test_id("cashout-button").click()
        print("Cashout button clicked.")

    def get_profit(self): 
        profit = self.page.get_by_test_id("profit-input").inner_text()
        print("Retrieved profit:", profit)
        return profit

    # --- Tile interactions ---
    def click_tile(self, index: int):
        print(f"Clicking tile at index {index}...")
        self.page.locator(".tile").nth(index - 1).click()

    def click_tiles(self, indices: list):
        for i in indices:
            self.click_tile(i)

    def get_tile_class(self, index: int):
        cls = self.page.locator(".tile").nth(index - 1).get_attribute("class")
        print(f"Tile {index} class: {cls}")
        return cls

    def get_safe_tiles(self):
        """Return indices of tiles that are unclicked and not mines."""
        all_tiles = self.page.locator(".tile")
        count = all_tiles.count()
        print(f"Checking {count} tiles for safe ones...")
        safe_indices = []
        for i in range(count):
            cls = all_tiles.nth(i).get_attribute("class")
            if "mine" not in cls:  # exclude known mines
                safe_indices.append(i + 1)  # +1 for human index
        print("Safe tiles found:", safe_indices)
        return safe_indices

    def get_mine_tiles(self):
        """Return indices of tiles marked as mines."""
        all_tiles = self.page.locator(".tile.mine")
        count = all_tiles.count()
        print(f"{count} mine tiles detected.")
        return [i + 1 for i in range(count)]
