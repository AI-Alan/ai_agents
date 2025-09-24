# test.py

from playwright.sync_api import sync_playwright
from pages.MinesPage import MinesPage

def run(playwright):
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()

    mines = MinesPage(page)

    # Script flow
    mines.navigate()
    mines.set_bet_amount("1")
    mines.set_bet_amount("0")
    mines.set_mines_count("4")
    mines.click_bet_button()
    mines.click_tile(0)
    mines.click_nth_button(16)
    mines.cash_out()
    mines.click_bet_button()
    mines.click_nth_button(7)

    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)
