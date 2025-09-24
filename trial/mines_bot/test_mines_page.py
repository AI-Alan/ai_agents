# test_mines_page.py
from playwright.sync_api import sync_playwright
from pages.MinesPage import MinesPage
import time

def test_mines_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        # Initialize MinesPage
        mines_page = MinesPage(page)
        
        try:
            print("🔄 Navigating to mines game...")
            mines_page.navigate()
            time.sleep(3)  # Wait for page to load
            
            print("🎮 Setting up new game...")
            mines_page.start_new_game(bet_amount="0", mines_count="3")
            time.sleep(2)  # Wait for game to start
            
            print("📊 Getting board state...")
            board = mines_page.get_board_state()
            print(f"Board state: {len(board)} tiles found")
            
            print("🎯 Testing tile click...")
            # Try clicking the first tile
            mines_page.click_tile(0)
            time.sleep(1)
            
            print("💰 Checking cashout availability...")
            can_cashout = mines_page.is_cashout_available()
            print(f"Can cashout: {can_cashout}")
            
            if can_cashout:
                print("💵 Cashing out...")
                mines_page.cash_out()
                time.sleep(1)
            
            print("✅ Test completed successfully!")
            
        except Exception as e:
            print(f"❌ Test failed: {e}")
        
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    test_mines_page() 