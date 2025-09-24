# Mines Bot - Page Object Model (POM) Implementation

## Overview

The Mines Bot has been updated to use the Page Object Model (POM) pattern for better maintainability, reusability, and cleaner code structure. This implementation provides a more robust and scalable approach to web automation with proper game flow management.

## What is POM?

Page Object Model is a design pattern that creates an object repository for web UI elements. It encapsulates the behavior and structure of a web page into a class, making the test code more maintainable and reusable.

## Game Flow

The mines game follows this specific sequence:

1. **Start Game**: Set bet amount → Select mines count → Click bet button
2. **Play Game**: Click tiles safely until cashout is available or hit a mine
3. **Stop Game**: Either cashout (win) or hit a mine (loss)
4. **Restart Game**: Repeat the start sequence for a new game

## File Structure

```
mines_bot/
├── pages/
│   └── MinesPage.py          # Main POM class for the mines game
├── tools/
│   ├── playwright_tools.py   # Updated to work with POM
│   ├── llm_solver.py
│   └── heuristics.py
├── main.py                   # Updated to use POM with proper game flow
├── crew.py                   # Updated to import POM
├── test.py                   # Basic POM test
├── test_pom.py              # Comprehensive POM tests
└── README_POM.md            # This file
```

## MinesPage Class Features

### Game Flow Methods
- `start_new_game(bet_amount, mines_count)` - Start a new game with proper sequence
- `restart_game(bet_amount, mines_count)` - Restart game with new settings
- `stop_game()` - Stop current game by cashing out
- `play_safe_move(row, col)` - Play a move and return the result

### Core Methods
- `navigate()` - Navigate to the mines game page
- `set_bet_amount(amount)` - Set the bet amount
- `set_mines_count(count)` - Set the number of mines
- `click_bet_button()` - Start the game
- `click_tile(index)` - Click a tile by index
- `click_tile_by_coordinates(row, col)` - Click a tile by coordinates
- `cash_out()` - Cash out the current game

### Game State Methods
- `get_board_state()` - Extract current board state
- `is_game_over()` - Check if game is over
- `is_game_won()` - Check if game is won
- `is_cashout_available()` - Check if cashout is available
- `is_game_active()` - Check if game is currently active
- `hit_mine()` - Check if last move hit a mine
- `wait_for_board_to_load()` - Wait for board to load

### Utility Methods
- `get_balance()` - Get current balance
- `is_logged_in()` - Check login status
- `get_current_bet_amount()` - Get current bet amount
- `get_current_mines_count()` - Get current mines count
- `get_game_stats()` - Get game statistics

## Usage Examples

### Basic Game Flow
```python
from pages.MinesPage import MinesPage
from playwright.sync_api import sync_playwright

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    
    mines_page = MinesPage(page)
    mines_page.navigate()
    
    # Start a new game
    mines_page.start_new_game(bet_amount="0", mines_count="3")
    
    # Play a move and check result
    result = mines_page.play_safe_move(0, 0)
    
    if result == 'safe':
        print("Safe move!")
    elif result == 'mine':
        print("Hit a mine!")
        mines_page.restart_game(bet_amount="0", mines_count="3")
    elif result == 'cashout_available':
        print("Cashout available!")
        mines_page.stop_game()
        mines_page.restart_game(bet_amount="0", mines_count="3")
    elif result == 'game_over':
        print("Game over!")
        mines_page.restart_game(bet_amount="0", mines_count="3")
```

### Integration with Main Bot
The main bot (`main.py`) now uses the proper game flow:

```python
# Initialize MinesPage POM
mines_page = MinesPage(page)
mines_page.navigate()

# Start the first game with proper sequence
mines_page.start_new_game(bet_amount="0", mines_count="3")

# Play moves and handle results
result = mines_page.play_safe_move(move['row'], move['col'])

if result == 'game_over':
    # Handle game over and restart
    mines_page.restart_game(bet_amount="0", mines_count="3")
elif result == 'mine':
    # Handle mine hit and restart
    mines_page.restart_game(bet_amount="0", mines_count="3")
elif result == 'cashout_available':
    # Handle cashout and restart
    mines_page.stop_game()
    mines_page.restart_game(bet_amount="0", mines_count="3")
```

## Game Result Types

The `play_safe_move()` method returns one of these results:

- `'safe'` - Move was successful, continue playing
- `'mine'` - Hit a mine, game over
- `'game_over'` - Game ended (loss)
- `'cashout_available'` - Can cash out for a win

## Benefits of POM Implementation

1. **Maintainability**: Changes to the website only require updates in the MinesPage class
2. **Reusability**: The same page object can be used across different tests
3. **Readability**: Test code is more readable and self-documenting
4. **Encapsulation**: Page-specific logic is encapsulated in the page object
5. **Error Handling**: Centralized error handling for page interactions
6. **Game Flow Management**: Proper handling of start → play → stop → restart cycle
7. **Result Tracking**: Clear feedback on move results and game state

## Running Tests

### Basic Test
```bash
python test.py
```

### Comprehensive POM Test
```bash
python test_pom.py
```

### Main Bot
```bash
python main.py
```

## Game Flow Best Practices

1. **Always use `start_new_game()`** instead of individual setup methods
2. **Check move results** after each `play_safe_move()` call
3. **Restart games properly** after game over or cashout
4. **Handle all result types** to avoid getting stuck
5. **Use proper delays** between actions for stability

## Updating Selectors

If the website changes, you only need to update the selectors in `pages/MinesPage.py`. The main bot and other files will continue to work without changes.

## Error Handling

The POM implementation includes robust error handling:
- Graceful handling of missing elements
- Timeout management for page loads
- Fallback strategies for different page states
- Proper game state validation

## Future Enhancements

Potential improvements for the POM:
1. Add more game-specific methods
2. Implement retry mechanisms
3. Add logging and debugging features
4. Create additional page objects for other parts of the site
5. Add configuration management for different environments
6. Implement game strategy patterns

## Troubleshooting

### Common Issues

1. **Element not found**: Check if the test IDs have changed on the website
2. **Timeout errors**: Increase timeout values in the POM methods
3. **Login issues**: Ensure you're logged in before running tests
4. **Game flow issues**: Make sure to use `start_new_game()` and check move results

### Debug Mode

To debug POM interactions, you can add logging:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## Contributing

When adding new features:
1. Add methods to the MinesPage class
2. Update tests to cover new functionality
3. Update this documentation
4. Ensure backward compatibility
5. Follow the established game flow patterns 