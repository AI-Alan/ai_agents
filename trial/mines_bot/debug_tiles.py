# debug_tiles.py
from playwright.sync_api import sync_playwright
from pages.MinesPage import MinesPage
import time

def debug_tiles():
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
            time.sleep(3)  # Wait for game to start
            
            print("🔍 Inspecting tiles...")
            
            # Get all tiles
            tiles = page.locator(".tile").all()
            print(f"Found {len(tiles)} tiles")
            
            # Inspect first few tiles
            for i in range(min(5, len(tiles))):
                tile = tiles[i]
                print(f"\n--- Tile {i} ---")
                print(f"HTML: {tile.inner_html()}")
                print(f"Classes: {tile.get_attribute('class')}")
                print(f"Data-row: {tile.get_attribute('data-row')}")
                print(f"Data-col: {tile.get_attribute('data-col')}")
                print(f"Text: {tile.inner_text()}")
                print(f"Is visible: {tile.is_visible()}")
                print(f"Is enabled: {tile.is_enabled()}")
            
            # Try different selectors
            print("\n🔍 Testing different selectors...")
            
            # Test 1: Basic tile selector
            try:
                first_tile = page.locator(".tile").first
                print(f"First tile selector works: {first_tile.is_visible()}")
            except Exception as e:
                print(f"First tile selector failed: {e}")
            
            # Test 2: Idle tile selector
            try:
                idle_tiles = page.locator(".tile.idle").all()
                print(f"Idle tiles found: {len(idle_tiles)}")
            except Exception as e:
                print(f"Idle tile selector failed: {e}")
            
            # Test 3: Hidden tile selector
            try:
                hidden_tiles = page.locator(".tile.hidden").all()
                print(f"Hidden tiles found: {len(hidden_tiles)}")
            except Exception as e:
                print(f"Hidden tile selector failed: {e}")
            
            # Test 4: Clickable tile selector
            try:
                clickable_tiles = page.locator(".tile:not(.mine):not(.revealed)").all()
                print(f"Clickable tiles found: {len(clickable_tiles)}")
            except Exception as e:
                print(f"Clickable tile selector failed: {e}")
            
            # Test 5: Try clicking first tile
            print("\n🎯 Testing tile click...")
            try:
                first_tile = page.locator(".tile").first
                if first_tile.is_visible():
                    print("Attempting to click first tile...")
                    first_tile.click()
                    time.sleep(1)
                    print("Click successful!")
                else:
                    print("First tile not visible")
            except Exception as e:
                print(f"Click failed: {e}")
            
            # Wait for user to see the results
            print("\n⏳ Waiting 10 seconds for you to inspect...")
            time.sleep(10)
            
        except Exception as e:
            print(f"❌ Debug failed: {e}")
        
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    debug_tiles() 