from playwright.sync_api import sync_playwright
from pages.StakeMinesPage import MinesPage
from agents.simple_q_solver import SimpleMinesSolver
import os
import random

def train_model(training_rounds=1000):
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
        solver = SimpleMinesSolver()
        solver.load("q_table.pkl")


        for game_count in range(training_rounds):
            mines_count = random.randint(2, 8)
            mines.start_new_game(bet_amount="0", mines_count=str(mines_count))
            solver.reset_round()

            profit_multiplier = 1.0
            state = solver.get_state(mines_count, 0.0, profit_multiplier, game_count)

            for step in range(25 - mines_count):
                action = solver.choose_action(state)

                if action == 25:
                    print("💵 Learner chose to CASH OUT.")
                    mines.cashout()
                    reward = round((profit_multiplier - 1.0) * 10, 2)  
                    done = True
                    solver.update_q_value(state, action, reward, state, done)
                    break


                solver.record_tile(action)
                mines.click_tile(action + 1)

                if mines.is_mine_hit():
                    print("💥 Mine hit!")
                    reward = -10
                    done = True
                    solver.update_q_value(state, action, reward, state, done)
                    break
                else:
                    reward = 1
                    profit_multiplier += 0.2
                    next_state = solver.get_state(mines_count, 0.0, profit_multiplier, game_count)
                    solver.update_q_value(state, action, reward, next_state, False)
                    state = next_state

        solver.save()
        context.close()
        print(f'completed {training_rounds} training rounds.')


if __name__ == "__main__":
    train_model(200)   #2200 # Run 5000 training episodes
