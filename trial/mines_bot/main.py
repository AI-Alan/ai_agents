# main.py
from crew import minesweeper_crew
from memory_manager import MemoryManager
from playwright.sync_api import sync_playwright, TimeoutError
from pages.MinesPage import MinesPage
from realtime_mine_detector import create_mine_detector
import time

def play_mines(url, max_steps=50, max_retries=3):
    memory = MemoryManager()

    profile_path = "/Users/amankumaryadav/playwright-chrome-profile"  # ✅ your persistent profile folder

    with sync_playwright() as p:
        try:
            context = p.chromium.launch_persistent_context(
                user_data_dir=profile_path,
                headless=False,
                args=["--start-maximized", "--disable-blink-features=AutomationControlled"],
                timeout=60000  # Increase timeout for context creation
            )
            
            page = context.pages[0] if context.pages else context.new_page()
            
            # Initialize MinesPage POM
            mines_page = MinesPage(page)
            
            # Initialize mine detector
            detector = create_mine_detector(mines_page)
            
            # Navigate with retry mechanism
            navigation_success = False
            for attempt in range(max_retries):
                try:
                    print(f"🔄 Navigation attempt {attempt + 1}/{max_retries}")
                    mines_page.navigate()
                    navigation_success = True
                    break
                except TimeoutError as e:
                    print(f"⚠️ Navigation timeout on attempt {attempt + 1}: {e}")
                    if attempt < max_retries - 1:
                        print("🔄 Retrying navigation...")
                        time.sleep(5)  # Wait before retry
                    else:
                        print("❌ All navigation attempts failed")
                        raise
                except Exception as e:
                    print(f"❌ Navigation error: {e}")
                    raise

            if not navigation_success:
                print("❌ Failed to navigate to the page")
                return

            # Start the first game with proper sequence and retry mechanism
            game_start_success = False
            for attempt in range(max_retries):
                try:
                    print(f"🎮 Game start attempt {attempt + 1}/{max_retries}")
                    mines_page.start_new_game(bet_amount="0", mines_count="4")
                    game_start_success = True
                    break
                except Exception as e:
                    print(f"⚠️ Game start failed on attempt {attempt + 1}: {e}")
                    if attempt < max_retries - 1:
                        print("🔄 Retrying game start...")
                        time.sleep(3)  # Wait before retry
                    else:
                        print("❌ All game start attempts failed")
                        raise

            if not game_start_success:
                print("❌ Failed to start the game")
                return

            # Reset detector for new game
            detector.start_new_game()

            for step in range(max_steps):
                try:
                    # Use POM method to get board state with retry
                    board = None
                    for attempt in range(3):
                        try:
                            board = mines_page.get_board_state()
                            if board:
                                break
                        except Exception as e:
                            print(f"⚠️ Board state retrieval failed on attempt {attempt + 1}: {e}")
                            if attempt < 2:
                                time.sleep(1)
                            else:
                                board = None  # crew will use vision_task

                    # Get mine detection analysis
                    detector.print_current_analysis()
                    
                    # Get safe move suggestions from detector
                    suggestions = detector.get_safe_move_suggestions()
                    
                    # Pass the current game state as input to the crew
                    move = minesweeper_crew.kickoff(inputs={
                        "memory": memory.get_recent_games(),
                        "board": board,
                        "safe_suggestions": suggestions
                    })

                    if not move or "row" not in move or "col" not in move:
                        print("No valid move received, stopping game...")
                        break

                    # Play the move and check the result with retry
                    result = None
                    for attempt in range(3):
                        try:
                            result = mines_page.play_safe_move(move['row'], move['col'])
                            break
                        except Exception as e:
                            print(f"⚠️ Move failed on attempt {attempt + 1}: {e}")
                            if attempt < 2:
                                time.sleep(1)
                            else:
                                result = 'error'
                    
                    # Record the move result in the detector
                    detector.record_move(move['row'], move['col'], result)
                    
                    if result == 'error':
                        print("❌ Failed to play move after all attempts")
                        break
                    elif result == 'game_over':
                        memory.save_game(board, move, "loss")
                        print("💥 Game Over! Hit a mine.")
                        # Restart the game for next round
                        try:
                            mines_page.restart_game(bet_amount="0", mines_count="3")
                        except Exception as e:
                            print(f"❌ Failed to restart game: {e}")
                            break
                        continue
                    elif result == 'mine':
                        memory.save_game(board, move, "loss")
                        print("💣 Hit a mine! Game over.")
                        # Restart the game for next round
                        try:
                            mines_page.restart_game(bet_amount="0", mines_count="3")
                        except Exception as e:
                            print(f"❌ Failed to restart game: {e}")
                            break
                        continue
                    elif result == 'cashout_available':
                        print("💰 Cashout available! Cashing out...")
                        try:
                            mines_page.stop_game()
                            memory.save_game(board, move, "win")
                            print("🎉 Successfully cashed out!")
                            # Restart the game for next round
                            mines_page.restart_game(bet_amount="0", mines_count="3")
                        except Exception as e:
                            print(f"❌ Failed to cash out or restart: {e}")
                            break
                        continue
                    elif result == 'safe':
                        print(f"✅ Safe move at ({move['row']}, {move['col']})")
                        # Continue playing
                        pass

                except Exception as e:
                    print(f"❌ Error during game step {step}: {e}")
                    # Try to restart the game
                    try:
                        mines_page.restart_game(bet_amount="0", mines_count="3")
                    except Exception as restart_error:
                        print(f"❌ Failed to restart after error: {restart_error}")
                        break

        except Exception as e:
            print(f"❌ Critical error: {e}")
        finally:
            try:
                context.close()
            except:
                pass

if __name__ == "__main__":
    play_mines("https://stake.bet/casino/games/mines")
