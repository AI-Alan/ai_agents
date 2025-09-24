# pages/MinesPage.py

from playwright.sync_api import Page
import time

class MinesPage:
    def __init__(self, page: Page):
        self.page = page

    def navigate(self):
        """Navigate to the mines game page."""
        self.page.goto("https://stake.bet/casino/games/mines")

    def set_bet_amount(self, amount: str):
        """Set the bet amount."""
        input_box = self.page.get_by_test_id("input-game-amount")
        input_box.click()
        input_box.click()  # Double click as shown in codegen
        input_box.fill(amount)

    def set_mines_count(self, count: str):
        """Set the number of mines."""
        mines_select = self.page.get_by_test_id("mines-count")
        mines_select.click()  # Click first as shown in codegen
        mines_select.select_option(count)

    def click_bet_button(self):
        """Click the bet button to start the game."""
        self.page.get_by_test_id("bet-button").click()

    def click_tile(self, index=0):
        """Click a tile by index."""
        self.page.locator(".tile").nth(index).click()

    def click_tile_by_coordinates(self, row: int, col: int):
        """Click a tile by row and column coordinates."""
        # Try multiple selector patterns as shown in codegen
        try:
            # First try the data attributes
            selector = f".tile[data-row='{row}'][data-col='{col}']"
            self.page.click(selector)
        except:
            try:
                # Try the nth-child pattern as shown in codegen
                # Calculate the index based on row and col (assuming 5x5 grid)
                index = row * 5 + col
                self.page.locator(f".tile:nth-child({index + 1})").click()
            except:
                # Fallback to first available tile
                self.page.locator(".tile").first.click()
        
        time.sleep(0.2)  # Small delay for animation

    def click_idle_tile(self, index=0):
        """Click an idle tile by index (as shown in codegen)."""
        self.page.locator(".tile.idle").nth(index).click()

    def cash_out(self):
        """Cash out the current game."""
        self.page.get_by_test_id("cashout-button").click()

    def click_nth_button(self, index):
        """Click the nth button on the page."""
        self.page.locator(f"button:nth-child({index})").click()

    def get_board_state(self) -> dict:
        """
        Extract the current board state.
        Returns: dict with (row, col) as keys and values: -1 (hidden), -9 (mine), 0-8 (numbers)
        """
        tiles = self.page.locator(".tile").all()
        board = {}
        for i, tile in enumerate(tiles):
            try:
                # Try to get row/col from data attributes
                row = int(tile.get_attribute("data-row"))
                col = int(tile.get_attribute("data-col"))
            except:
                # Fallback: calculate from index (assuming 5x5 grid)
                row = i // 5
                col = i % 5
            
            classes = tile.get_attribute("class")
            if "hidden" in classes or "idle" in classes:
                value = -1
            elif "mine" in classes:
                value = -9
            else:
                text = tile.inner_text().strip()
                value = int(text) if text.isdigit() else 0
            board[(row, col)] = value
        return board

    def is_game_over(self) -> bool:
        """Check if the game is over (loss)."""
        body_text = self.page.inner_text("body")
        return "Game Over" in body_text or "game over" in body_text.lower()

    def is_game_won(self) -> bool:
        """Check if the game is won."""
        body_text = self.page.inner_text("body")
        return "You Win" in body_text or "you win" in body_text.lower()

    def is_cashout_available(self) -> bool:
        """Check if cashout button is available."""
        try:
            cashout_button = self.page.get_by_test_id("cashout-button")
            return cashout_button.is_visible() and cashout_button.is_enabled()
        except:
            return False

    def wait_for_board_to_load(self, timeout: int = 5000):
        """Wait for the game board to load."""
        self.page.wait_for_selector(".tile", timeout=timeout)

    def get_balance(self) -> str:
        """Get the current balance."""
        try:
            balance_element = self.page.locator("[data-testid='balance']").first
            return balance_element.inner_text()
        except:
            return "0"

    def is_logged_in(self) -> bool:
        """Check if user is logged in."""
        try:
            # Look for elements that indicate logged in state
            profile_elements = self.page.locator("[data-testid*='profile'], [data-testid*='user']")
            return profile_elements.count() > 0
        except:
            return False

    def restart_game(self, bet_amount: str = "0", mines_count: str = "3"):
        """Restart the game by setting up a new game."""
        self.start_new_game(bet_amount, mines_count)

    def start_new_game(self, bet_amount: str = "0", mines_count: str = "3"):
        """Start a new game with the specified bet amount and mines count."""
        self.set_bet_amount(bet_amount)
        self.set_mines_count(mines_count)
        self.click_bet_button()
        self.wait_for_board_to_load()

    def play_safe_move(self, row: int, col: int) -> str:
        """Play a move at the specified coordinates and return the result."""
        try:
            self.click_tile_by_coordinates(row, col)
            time.sleep(0.5)  # Wait for animation
            
            # Check the result
            if self.is_game_over():
                return 'game_over'
            elif self.is_cashout_available():
                return 'cashout_available'
            elif self.is_mine_hit(row, col):
                return 'mine'
            else:
                return 'safe'
        except Exception as e:
            print(f"Error playing move: {e}")
            return 'error'

    def is_mine_hit(self, row: int, col: int) -> bool:
        """Check if a mine was hit at the specified coordinates."""
        try:
            # Try multiple selector patterns
            try:
                selector = f".tile[data-row='{row}'][data-col='{col}']"
                tile = self.page.locator(selector)
            except:
                # Fallback to nth-child
                index = row * 5 + col
                tile = self.page.locator(f".tile:nth-child({index + 1})")
            
            classes = tile.get_attribute("class")
            return "mine" in classes if classes else False
        except:
            return False

    def stop_game(self) -> bool:
        """Stop the current game by cashing out if available."""
        try:
            if self.is_cashout_available():
                self.cash_out()
                return True
            return False
        except:
            return False

    def is_game_active(self) -> bool:
        """Check if a game is currently active."""
        try:
            # Check if there are visible tiles and no game over state
            tiles = self.page.locator(".tile").all()
            return len(tiles) > 0 and not self.is_game_over()
        except:
            return False

    def get_current_bet_amount(self) -> str:
        """Get the current bet amount."""
        try:
            input_box = self.page.get_by_test_id("input-game-amount")
            return input_box.input_value()
        except:
            return "0"

    def get_current_mines_count(self) -> str:
        """Get the current mines count."""
        try:
            mines_select = self.page.get_by_test_id("mines-count")
            return mines_select.input_value()
        except:
            return "3"

    def get_game_stats(self) -> dict:
        """Get current game statistics if available."""
        stats = {}
        try:
            # Try to get various game stats
            stats_elements = self.page.locator("[data-testid*='stat'], [data-testid*='score']")
            for i in range(stats_elements.count()):
                element = stats_elements.nth(i)
                label = element.get_attribute("data-testid") or f"stat_{i}"
                value = element.inner_text()
                stats[label] = value
        except:
            pass
        return stats
