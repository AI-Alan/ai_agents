# test_pom.py - Comprehensive test for MinesPage POM

from playwright.sync_api import sync_playwright
from pages.MinesPage import MinesPage
import time

def test_mines_page_pom():
    """Test all MinesPage POM functionality."""
    
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # Initialize MinesPage
        mines_page = MinesPage(page)
        
        print("🧪 Testing MinesPage POM functionality...")
        
        # Test 1: Navigation
        print("1. Testing navigation...")
        mines_page.navigate()
        time.sleep(2)
        
        # Test 2: Check login status
        print("2. Checking login status...")
        is_logged_in = mines_page.is_logged_in()
        print(f"   Logged in: {is_logged_in}")
        
        # Test 3: Start new game with proper sequence
        print("3. Starting new game...")
        mines_page.start_new_game(bet_amount="0", mines_count="3")
        
        # Test 4: Get board state
        print("4. Getting board state...")
        board_state = mines_page.get_board_state()
        print(f"   Board state: {len(board_state)} tiles found")
        
        # Test 5: Check game status
        print("5. Checking game status...")
        is_active = mines_page.is_game_active()
        is_over = mines_page.is_game_over()
        can_cashout = mines_page.is_cashout_available()
        print(f"   Game active: {is_active}")
        print(f"   Game over: {is_over}")
        print(f"   Can cashout: {can_cashout}")
        
        # Test 6: Get current settings
        print("6. Getting current settings...")
        current_bet = mines_page.get_current_bet_amount()
        current_mines = mines_page.get_current_mines_count()
        print(f"   Current bet: {current_bet}")
        print(f"   Current mines: {current_mines}")
        
        # Test 7: Play a safe move
        print("7. Playing a safe move...")
        result = mines_page.play_safe_move(0, 0)
        print(f"   Move result: {result}")
        
        # Test 8: Get balance
        print("8. Getting balance...")
        balance = mines_page.get_balance()
        print(f"   Balance: {balance}")
        
        # Test 9: Get game stats
        print("9. Getting game stats...")
        stats = mines_page.get_game_stats()
        print(f"   Stats: {stats}")
        
        # Test 10: Stop game if cashout available
        if can_cashout:
            print("10. Stopping game...")
            stopped = mines_page.stop_game()
            print(f"   Game stopped: {stopped}")
        
        # Test 11: Restart game
        print("11. Restarting game...")
        mines_page.restart_game(bet_amount="0", mines_count="4")
        
        print("✅ All POM tests completed!")
        
        context.close()
        browser.close()

def test_automated_game():
    """Test automated game play using POM with proper game flow."""
    
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        mines_page = MinesPage(page)
        
        print("🎮 Testing automated game play with proper flow...")
        
        # Setup game with proper sequence
        mines_page.navigate()
        mines_page.start_new_game(bet_amount="0", mines_count="3")
        
        # Play a few moves with proper result checking
        moves = [(0, 0), (1, 1), (2, 2), (3, 3)]
        
        for i, (row, col) in enumerate(moves):
            print(f"Move {i+1}: Playing ({row}, {col})")
            result = mines_page.play_safe_move(row, col)
            print(f"   Result: {result}")
            
            # Handle different results
            if result == 'game_over':
                print("   💥 Game Over!")
                mines_page.restart_game(bet_amount="0", mines_count="3")
                break
            elif result == 'mine':
                print("   💣 Hit a mine!")
                mines_page.restart_game(bet_amount="0", mines_count="3")
                break
            elif result == 'cashout_available':
                print("   💰 Cashing out...")
                mines_page.stop_game()
                print("   🎉 Successfully cashed out!")
                mines_page.restart_game(bet_amount="0", mines_count="3")
                break
            elif result == 'safe':
                print("   ✅ Safe move!")
                # Continue to next move
                pass
        
        print("✅ Automated game test completed!")
        
        context.close()
        browser.close()

def test_game_lifecycle():
    """Test complete game lifecycle: start → play → stop → restart."""
    
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        mines_page = MinesPage(page)
        
        print("🔄 Testing complete game lifecycle...")
        
        # Lifecycle 1: Start → Play → Stop
        print("1. Starting first game...")
        mines_page.navigate()
        mines_page.start_new_game(bet_amount="0", mines_count="3")
        
        print("2. Playing a move...")
        result = mines_page.play_safe_move(0, 0)
        print(f"   Result: {result}")
        
        print("3. Stopping game...")
        if mines_page.is_cashout_available():
            mines_page.stop_game()
            print("   ✅ Game stopped via cashout")
        else:
            print("   ⚠️ Cashout not available")
        
        # Lifecycle 2: Restart with different settings
        print("4. Restarting with different settings...")
        mines_page.restart_game(bet_amount="0", mines_count="4")
        
        print("5. Playing another move...")
        result = mines_page.play_safe_move(1, 1)
        print(f"   Result: {result}")
        
        print("✅ Game lifecycle test completed!")
        
        context.close()
        browser.close()

if __name__ == "__main__":
    # Run all tests
    test_mines_page_pom()
    print("\n" + "="*50 + "\n")
    test_automated_game()
    print("\n" + "="*50 + "\n")
    test_game_lifecycle() 