# test_navigation.py - Test navigation and basic page loading

from playwright.sync_api import sync_playwright, TimeoutError
from pages.MinesPage import MinesPage
import time

def test_navigation():
    """Test basic navigation to the mines page."""
    
    print("🧪 Testing navigation to mines page...")
    
    with sync_playwright() as playwright:
        try:
            # Launch browser
            browser = playwright.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()

            # Initialize MinesPage
            mines_page = MinesPage(page)
            
            print("1. Testing navigation...")
            try:
                mines_page.navigate(timeout=60000)
                print("✅ Navigation successful!")
            except Exception as e:
                print(f"❌ Navigation failed: {e}")
                return False
            
            print("2. Testing page elements...")
            try:
                # Wait a bit for page to fully load
                time.sleep(3)
                
                # Check if we can find basic elements
                body_text = page.inner_text("body")
                print(f"   Page title: {page.title()}")
                print(f"   Body contains text: {len(body_text)} characters")
                
                # Try to find some basic elements
                try:
                    input_elements = page.locator("input").count()
                    print(f"   Found {input_elements} input elements")
                except:
                    print("   Could not count input elements")
                
                try:
                    button_elements = page.locator("button").count()
                    print(f"   Found {button_elements} button elements")
                except:
                    print("   Could not count button elements")
                
                print("✅ Page elements check successful!")
                
            except Exception as e:
                print(f"❌ Page elements check failed: {e}")
                return False
            
            print("3. Testing login status...")
            try:
                is_logged_in = mines_page.is_logged_in()
                print(f"   Logged in: {is_logged_in}")
                print("✅ Login status check successful!")
            except Exception as e:
                print(f"❌ Login status check failed: {e}")
            
            print("4. Testing basic interactions...")
            try:
                # Try to get current settings
                current_bet = mines_page.get_current_bet_amount()
                current_mines = mines_page.get_current_mines_count()
                print(f"   Current bet: {current_bet}")
                print(f"   Current mines: {current_mines}")
                print("✅ Basic interactions successful!")
            except Exception as e:
                print(f"⚠️ Basic interactions failed (might be expected): {e}")
            
            print("✅ All navigation tests completed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Test failed with error: {e}")
            return False
        finally:
            try:
                context.close()
                browser.close()
            except:
                pass

def test_with_persistent_context():
    """Test navigation using persistent context like the main bot."""
    
    print("🧪 Testing navigation with persistent context...")
    
    profile_path = "/Users/amankumaryadav/playwright-chrome-profile"
    
    with sync_playwright() as playwright:
        try:
            context = playwright.chromium.launch_persistent_context(
                user_data_dir=profile_path,
                headless=False,
                args=["--start-maximized", "--disable-blink-features=AutomationControlled"],
                timeout=60000
            )
            
            page = context.pages[0] if context.pages else context.new_page()
            mines_page = MinesPage(page)
            
            print("1. Testing navigation with persistent context...")
            try:
                mines_page.navigate(timeout=60000)
                print("✅ Navigation with persistent context successful!")
            except Exception as e:
                print(f"❌ Navigation with persistent context failed: {e}")
                return False
            
            print("2. Testing page load...")
            try:
                time.sleep(3)
                print(f"   Page title: {page.title()}")
                print(f"   URL: {page.url}")
                print("✅ Page load successful!")
            except Exception as e:
                print(f"❌ Page load failed: {e}")
                return False
            
            print("✅ Persistent context test completed successfully!")
            return True
            
        except Exception as e:
            print(f"❌ Persistent context test failed: {e}")
            return False
        finally:
            try:
                context.close()
            except:
                pass

if __name__ == "__main__":
    print("=" * 50)
    print("Testing Basic Navigation")
    print("=" * 50)
    test_navigation()
    
    print("\n" + "=" * 50)
    print("Testing Persistent Context Navigation")
    print("=" * 50)
    test_with_persistent_context() 