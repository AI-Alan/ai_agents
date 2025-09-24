from playwright.sync_api import Page

class MinesPage:
    def __init__(self, page: Page):
        self.page = page
        self.page.goto("https://stake.bet/casino/games/mines")
        self.page.wait_for_load_state("networkidle")
        print("Page fully loaded and idle.")

        self.bet_amount = "0"

    # --- Game controls ---
    def start_new_game(self, bet_amount="0", mines_count="3"):
        self.bet_amount = bet_amount
        print("🕵️ Checking game state...")

        cash_out_btn = self.page.locator('[data-testid="cashout-button"]')

        try:
            if cash_out_btn.is_visible(timeout=1000):
                print("🟡 Detected an active game in progress.")

                if cash_out_btn.is_enabled():
                    print("🟢 Cashout button is enabled. Cashing out...")
                    self.cashout()
                else:
                    print("🟠 Cashout button is disabled. Clicking tile to unlock game...")
                    self.click_tile(1)
                    self.human_delay()

                    if not self.is_mine_hit():
                        print("✅ Safe tile clicked. Attempting to cashout...")
                        self.cashout()
                    else:
                        print("💥 Mine hit. Skipping cashout.")
            else:
                print("✅ No active game detected. Ready to start a new one.")

        except Exception as e:
            print(f"⚠️ Error checking game state: {e}")

        print(f"🎯 Starting new game with ${bet_amount} and {mines_count} mines.")
        self.human_delay()

        try:
            self.page.get_by_test_id("input-game-amount").click()
            self.page.get_by_test_id("input-game-amount").fill(bet_amount)
            self.page.get_by_test_id("mines-count").select_option(mines_count)

            self.page.get_by_test_id("bet-button").click()
            print("✅ New game started.")
        except Exception as e:
            print(f"❌ Failed to start new game: {e}")


    def cashout(self):
        print("💵 Attempting to cashout...")
        self.human_delay()

        cashout_btn = self.page.locator('[data-testid="cashout-button"]')

        try:
            if cashout_btn.is_visible(timeout=500) and cashout_btn.is_enabled():
                cashout_btn.click()
                print("✅ Cashout successful.")
            else:
                print("❌ Cashout button is not clickable (not visible or disabled).")
        except Exception as e:
            print(f"⚠️ Error during cashout: {e}")


    def is_mine_hit(self) -> bool:
        """Returns True if the mine effect button is visible, meaning a mine was hit."""
        mine_effect_btn = self.page.get_by_role("button", name="mine effect")
        self.human_delay()
        try:
            return mine_effect_btn.is_visible()
        except:
            return False


    def get_profit(self):
        profit = self.page.get_by_test_id("profit-input").inner_text()
        print(f"Profit: {profit}")
        return profit
    


    # --- Tile interactions ---
    def click_tile(self, index: int):
      
        tile = self.page.locator(".tile").nth(index - 1)
        self.human_delay()
        tile.click()
        
        print(f"Clicked tile {index}...")



    def click_tiles(self, indices: list[int]):
        for i in indices:
            self.click_tile(i)
    def human_delay(self, ms: int = 1000):
        """Simulates a short human-like delay."""
        self.page.wait_for_timeout(ms)


    


