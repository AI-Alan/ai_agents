# tools/playwright_tools.py
from crewai.tools import tool
from playwright.sync_api import Page
from pages.MinesPage import MinesPage

# Function to extract board state
def get_board_state_fn(page: Page) -> dict:
    """
    Extracts the Minesweeper board from the page DOM.
    -1: hidden, -9: mine, 0–8: number
    """
    tiles = page.locator(".tile").all()
    board = {}
    for tile in tiles:
        row = int(tile.get_attribute("data-row"))
        col = int(tile.get_attribute("data-col"))
        classes = tile.get_attribute("class")
        if "hidden" in classes:
            value = -1
        elif "mine" in classes:
            value = -9
        else:
            text = tile.inner_text().strip()
            value = int(text) if text.isdigit() else 0
        board[(row, col)] = value
    return board

# Function to click on a tile
def click_tile_fn(page: Page, row: int, col: int) -> str:
    """
    Clicks the tile at the specified coordinates.
    """
    selector = f".tile[data-row='{row}'][data-col='{col}']"
    page.click(selector)
    page.wait_for_timeout(200)
    return f"Clicked tile at ({row}, {col})"


def setup_bet_and_start(page: Page, bet_amount: float = 0.0, mines: int = 3):
    """
    Sets the bet amount, selects the number of mines from dropdown, clicks Bet, and waits for the board to be active.
    Uses the MinesPage POM for better maintainability.
    """
    mines_page = MinesPage(page)

    # Set bet amount
    mines_page.set_bet_amount(str(bet_amount))
    
    # Set number of mines
    mines_page.set_mines_count(str(mines))

    # Click the Bet button
    mines_page.click_bet_button()
    page.wait_for_timeout(500)

    # Wait for the board to become active (tiles clickable)
    page.wait_for_selector(".tile", timeout=5000)
    print("[INFO] Bet placed, game started, board is active.")
    return f"Set bet to {bet_amount}, mines to {mines}, and started game."


@tool("get_board_state")
def get_board_state(page) -> dict:
    ''' Get the current Minesweeper board state from the page.'''
    tiles = page.locator(".tile").all()
    board = {}
    for tile in tiles:
        row = int(tile.get_attribute("data-row"))
        col = int(tile.get_attribute("data-col"))
        classes = tile.get_attribute("class")
        if "hidden" in classes:
            value = -1
        elif "mine" in classes:
            value = -9
        else:
            text = tile.inner_text().strip()
            value = int(text) if text.isdigit() else 0
        board[(row, col)] = value
    return board


@tool("click_tile")
def click_tile(page, row: int, col: int) -> str:
    '''Click a tile at (row, col)'''
    selector = f".tile[data-row='{row}'][data-col='{col}']"
    page.click(selector)
    page.wait_for_timeout(200)
    return f"Clicked tile at ({row}, {col})."


# New POM-based functions for better integration
def get_mines_page(page: Page) -> MinesPage:
    """
    Returns a MinesPage instance for the given page.
    """
    return MinesPage(page)


def setup_game_with_pom(page: Page, bet_amount: str = "0", mines: str = "3"):
    """
    Sets up a new game using the MinesPage POM.
    """
    mines_page = MinesPage(page)
    mines_page.navigate()
    mines_page.start_new_game(bet_amount, mines)
    return mines_page


def click_tile_with_pom(mines_page: MinesPage, index: int = 0) -> str:
    """
    Clicks a tile using the MinesPage POM.
    """
    mines_page.click_tile(index)
    return f"Clicked tile at index {index}"


def cash_out_with_pom(mines_page: MinesPage) -> str:
    """
    Cashes out using the MinesPage POM.
    """
    mines_page.cash_out()
    return "Cashed out successfully"


def start_new_game_with_pom(mines_page: MinesPage, bet_amount: str = "0", mines_count: str = "3") -> str:
    """
    Starts a new game using the MinesPage POM with proper sequence.
    """
    mines_page.start_new_game(bet_amount, mines_count)
    return f"Started new game with bet={bet_amount}, mines={mines_count}"


def restart_game_with_pom(mines_page: MinesPage, bet_amount: str = "0", mines_count: str = "3") -> str:
    """
    Restarts the game using the MinesPage POM.
    """
    mines_page.restart_game(bet_amount, mines_count)
    return f"Restarted game with bet={bet_amount}, mines={mines_count}"


def play_safe_move_with_pom(mines_page: MinesPage, row: int, col: int) -> str:
    """
    Plays a safe move using the MinesPage POM and returns the result.
    """
    result = mines_page.play_safe_move(row, col)
    return f"Move result: {result}"


def stop_game_with_pom(mines_page: MinesPage) -> str:
    """
    Stops the current game using the MinesPage POM.
    """
    success = mines_page.stop_game()
    return f"Game stopped: {success}"


def get_game_status_with_pom(mines_page: MinesPage) -> dict:
    """
    Gets comprehensive game status using the MinesPage POM.
    """
    status = {
        "is_active": mines_page.is_game_active(),
        "is_over": mines_page.is_game_over(),
        "can_cashout": mines_page.is_cashout_available(),
        "current_bet": mines_page.get_current_bet_amount(),
        "current_mines": mines_page.get_current_mines_count(),
        "balance": mines_page.get_balance()
    }
    return status