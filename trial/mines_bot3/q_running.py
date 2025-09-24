from playwright.sync_api import sync_playwright
from pages.StakeMinesPage import MinesPage
from solver.simple_q_solver import SimpleMinesSolver
import os

def main():
    profile_path = "/Users/amankumaryadav/playwright-automation-chrome-profile"
    os.makedirs(profile_path, exist_ok=True)

    with sync_playwright() as p:
        context = p.chromium.launch_persistent_context(
            user_data_dir=profile_path,
            headless=False,
            channel="chrome",
            args=[
                "--start-maximized",
                "--disable-blink-features=AutomationControlled",
                "--disable-dev-shm-usage",
                "--disable-background-networking",
                "--disable-renderer-backgrounding",
                "--disable-background-timer-throttling",
                "--no-default-browser-check",
                "--no-first-run",
            ]
        )

        page = context.pages[0] if context.pages else context.new_page()
        mines = MinesPage(page)

        # Load solver and Q-table
        solver = SimpleMinesSolver()
        try:
            solver.load()
            print("✅ Q-table loaded.")
        except:
            print("🆕 No Q-table found. Starting fresh.")

        total_games = 0

        while True:
            # --- Choose number of mines dynamically ---
            mines_count = solver.choose_mines_count()
            print(f"🎮 Game #{total_games+1} | Mines: {mines_count}")

            # Start game
            mines.start_new_game(bet_amount="0", mines_count=f"{mines_count}")
            solver.reset_round()

            # State before clicking any tile
            state = solver.get_state(
                mines_count=mines_count,
                bet_amount=0.0,
                profit_multiplier=1.0,
                games_played=total_games
            )

            for step in range(25 - mines_count):
                action = solver.choose_tile(state)
                if action is None:
                    break

                solver.record_tile(action)
                mines.click_tile(action + 1)  # tiles are 1-indexed

                if mines.is_mine_hit():
                    print("💥 Mine hit!")
                    reward = -10
                    done = True
                else:
                    reward = 1 + step
                    done = False

                profit_multiplier = 1.0 + (step + 1) * 0.2

                next_state = solver.get_state(
                    mines_count=mines_count,
                    bet_amount=0.0,
                    profit_multiplier=profit_multiplier,
                    games_played=total_games
                )

                solver.update_q_value(state, action, reward, next_state, done)

                if done:
                    break

                # Decision to cashout (learned)
                if solver.should_cashout(state, step):
                    print("💰 Cashing out by policy...")
                    mines.cashout()
                    solver.update_q_value(state, action, 10, state, True)
                    break

                state = next_state

            total_games += 1
            solver.save()

        context.close()

if __name__ == "__main__":
    main()
