# mines_detector.py
from playwright.sync_api import sync_playwright, Page
from pages.MinesPage import MinesPage
import time
import json
from typing import Dict, List, Tuple, Set
import random

class MinesDetector:
    def __init__(self, page: Page):
        self.page = page
        self.mines_page = MinesPage(page)
        self.mine_positions: Set[Tuple[int, int]] = set()
        self.safe_positions: Set[Tuple[int, int]] = set()
        self.known_positions: Dict[Tuple[int, int], int] = {}  # (row, col) -> value
        self.game_history: List[Dict] = []
        self.current_game_moves: List[Tuple[int, int]] = []
        
    def start_detection(self, bet_amount: str = "0", mines_count: str = "3"):
        """Start a new game and begin mine detection."""
        print("🎮 Starting new game for mine detection...")
        self.mines_page.start_new_game(bet_amount, mines_count)
        time.sleep(2)
        
        # Reset for new game
        self.mine_positions.clear()
        self.safe_positions.clear()
        self.known_positions.clear()
        self.current_game_moves.clear()
        
        print(f"🔍 Starting mine detection with {mines_count} mines...")
        
    def get_board_state(self) -> Dict[Tuple[int, int], int]:
        """Get current board state with revealed numbers."""
        return self.mines_page.get_board_state()
    
    def analyze_board_for_safe_moves(self) -> List[Tuple[int, int]]:
        """Analyze the current board to find safe moves using minesweeper logic."""
        board = self.get_board_state()
        safe_moves = []
        
        # Find revealed numbers
        revealed_numbers = {}
        for pos, value in board.items():
            if value >= 0 and value <= 8:  # Revealed number
                revealed_numbers[pos] = value
        
        # For each revealed number, check if we can determine safe moves
        for (row, col), number in revealed_numbers.items():
            neighbors = self.get_neighbors(row, col)
            hidden_neighbors = []
            flagged_neighbors = []
            
            for nr, nc in neighbors:
                if (nr, nc) in board:
                    if board[(nr, nc)] == -1:  # Hidden
                        hidden_neighbors.append((nr, nc))
                    elif board[(nr, nc)] == -9:  # Mine/flagged
                        flagged_neighbors.append((nr, nc))
            
            # If number equals flagged neighbors, all hidden neighbors are safe
            if len(flagged_neighbors) == number:
                safe_moves.extend(hidden_neighbors)
            
            # If hidden neighbors + flagged neighbors equals number, all hidden are mines
            if len(hidden_neighbors) + len(flagged_neighbors) == number:
                for nr, nc in hidden_neighbors:
                    self.mine_positions.add((nr, nc))
        
        return list(set(safe_moves))  # Remove duplicates
    
    def get_neighbors(self, row: int, col: int) -> List[Tuple[int, int]]:
        """Get all 8 neighbors of a position."""
        neighbors = []
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                nr, nc = row + dr, col + dc
                if 0 <= nr < 5 and 0 <= nc < 5:  # Assuming 5x5 grid
                    neighbors.append((nr, nc))
        return neighbors
    
    def detect_mines_by_pattern_analysis(self) -> Set[Tuple[int, int]]:
        """Detect mines by analyzing patterns from previous games."""
        if not self.game_history:
            return set()
        
        # Analyze patterns from successful games
        successful_patterns = []
        for game in self.game_history:
            if game.get('result') == 'win':
                successful_patterns.append(game.get('moves', []))
        
        # Find common patterns in successful games
        common_safe_positions = set()
        if successful_patterns:
            # Find positions that were safe in multiple successful games
            position_counts = {}
            for pattern in successful_patterns:
                for pos in pattern:
                    position_counts[pos] = position_counts.get(pos, 0) + 1
            
            # Positions that were safe in more than 50% of successful games
            threshold = len(successful_patterns) * 0.5
            for pos, count in position_counts.items():
                if count >= threshold:
                    common_safe_positions.add(pos)
        
        return common_safe_positions
    
    def detect_mines_by_behavior_analysis(self) -> Set[Tuple[int, int]]:
        """Detect mines by analyzing game behavior and timing."""
        board = self.get_board_state()
        suspicious_positions = set()
        
        # Check for positions that consistently cause losses
        loss_positions = set()
        for game in self.game_history:
            if game.get('result') == 'loss' and game.get('last_move'):
                loss_positions.add(game['last_move'])
        
        # Positions that caused losses in multiple games are suspicious
        for pos in loss_positions:
            loss_count = sum(1 for game in self.game_history 
                           if game.get('result') == 'loss' and game.get('last_move') == pos)
            if loss_count >= 2:  # Suspicious if caused loss in 2+ games
                suspicious_positions.add(pos)
        
        return suspicious_positions
    
    def make_smart_move(self) -> Tuple[int, int]:
        """Make a smart move based on all detection methods."""
        # First, try to find safe moves using minesweeper logic
        safe_moves = self.analyze_board_for_safe_moves()
        if safe_moves:
            move = safe_moves[0]
            print(f"🎯 Found safe move using logic: {move}")
            return move
        
        # If no safe moves found, use pattern analysis
        pattern_safe = self.detect_mines_by_pattern_analysis()
        available_positions = self.get_available_positions()
        pattern_safe_available = pattern_safe.intersection(available_positions)
        
        if pattern_safe_available:
            move = random.choice(list(pattern_safe_available))
            print(f"🎯 Found safe move using pattern analysis: {move}")
            return move
        
        # If still no safe moves, avoid suspicious positions
        suspicious = self.detect_mines_by_behavior_analysis()
        available_safe = available_positions - suspicious
        
        if available_safe:
            move = random.choice(list(available_safe))
            print(f"🎯 Found move avoiding suspicious positions: {move}")
            return move
        
        # Last resort: random move
        if available_positions:
            move = random.choice(list(available_positions))
            print(f"🎯 Making random move: {move}")
            return move
        
        # If no positions available, return None
        return None
    
    def get_available_positions(self) -> Set[Tuple[int, int]]:
        """Get all available (hidden) positions."""
        board = self.get_board_state()
        available = set()
        for pos, value in board.items():
            if value == -1:  # Hidden
                available.add(pos)
        return available
    
    def play_move(self, row: int, col: int) -> str:
        """Play a move and return the result."""
        try:
            result = self.mines_page.play_safe_move(row, col)
            self.current_game_moves.append((row, col))
            
            if result == 'mine' or result == 'game_over':
                # This position has a mine
                self.mine_positions.add((row, col))
                print(f"💣 Mine detected at ({row}, {col})")
            elif result == 'safe':
                # This position is safe
                self.safe_positions.add((row, col))
                print(f"✅ Safe position at ({row}, {col})")
            
            return result
        except Exception as e:
            print(f"❌ Error playing move: {e}")
            return 'error'
    
    def run_detection_session(self, num_games: int = 10):
        """Run a full detection session across multiple games."""
        print(f"🚀 Starting mine detection session for {num_games} games...")
        
        for game_num in range(num_games):
            print(f"\n🎮 Game {game_num + 1}/{num_games}")
            
            try:
                # Start new game
                self.start_detection()
                
                # Play until game ends
                max_moves = 20
                for move_num in range(max_moves):
                    # Get smart move
                    move = self.make_smart_move()
                    if move is None:
                        print("❌ No available moves")
                        break
                    
                    # Play the move
                    result = self.play_move(*move)
                    
                    if result in ['mine', 'game_over']:
                        # Game lost, record the game
                        self.record_game('loss', move)
                        print(f"💥 Game lost on move {move_num + 1}")
                        break
                    elif result == 'cashout_available':
                        # Game won, cash out
                        self.mines_page.cash_out()
                        self.record_game('win', move)
                        print(f"🎉 Game won on move {move_num + 1}")
                        break
                    elif result == 'safe':
                        # Continue playing
                        continue
                    else:
                        print(f"❌ Unexpected result: {result}")
                        break
                
                # Wait between games
                time.sleep(2)
                
            except Exception as e:
                print(f"❌ Error in game {game_num + 1}: {e}")
                continue
        
        # Print detection results
        self.print_detection_results()
    
    def record_game(self, result: str, last_move: Tuple[int, int]):
        """Record game results for pattern analysis."""
        game_record = {
            'result': result,
            'moves': self.current_game_moves.copy(),
            'last_move': last_move,
            'mine_positions': list(self.mine_positions),
            'safe_positions': list(self.safe_positions)
        }
        self.game_history.append(game_record)
    
    def print_detection_results(self):
        """Print the detection results and statistics."""
        print("\n" + "="*50)
        print("🔍 MINE DETECTION RESULTS")
        print("="*50)
        
        # Overall statistics
        total_games = len(self.game_history)
        wins = sum(1 for game in self.game_history if game['result'] == 'win')
        losses = total_games - wins
        
        print(f"📊 Games played: {total_games}")
        print(f"✅ Wins: {wins}")
        print(f"❌ Losses: {losses}")
        print(f"📈 Win rate: {wins/total_games*100:.1f}%" if total_games > 0 else "📈 Win rate: 0%")
        
        # Mine detection statistics
        all_mine_positions = set()
        for game in self.game_history:
            all_mine_positions.update(game['mine_positions'])
        
        print(f"\n💣 Total unique mine positions detected: {len(all_mine_positions)}")
        if all_mine_positions:
            print("💣 Mine positions:")
            for pos in sorted(all_mine_positions):
                print(f"   - {pos}")
        
        # Pattern analysis
        print(f"\n🎯 Pattern analysis:")
        pattern_safe = self.detect_mines_by_pattern_analysis()
        print(f"   Positions safe in successful patterns: {len(pattern_safe)}")
        
        suspicious = self.detect_mines_by_behavior_analysis()
        print(f"   Suspicious positions (caused losses): {len(suspicious)}")
        
        # Save results to file
        self.save_results()
    
    def save_results(self):
        """Save detection results to a JSON file."""
        results = {
            'game_history': self.game_history,
            'detected_mines': list(self.mine_positions),
            'safe_positions': list(self.safe_positions),
            'timestamp': time.time()
        }
        
        with open('mines_detection_results.json', 'w') as f:
            json.dump(results, f, indent=2)
        
        print(f"\n💾 Results saved to mines_detection_results.json")

def main():
    """Main function to run the mines detector."""
    with sync_playwright() as p:
        profile_path = "/Users/amankumaryadav/playwright-chrome-profile"  # ✅ your persistent profile folder
        context = p.chromium.launch_persistent_context(
                user_data_dir=profile_path,
                headless=False,
                args=["--start-maximized", "--disable-blink-features=AutomationControlled"],
                timeout=60000  # Increase timeout for context creation
            )
            
        page = context.pages[0] if context.pages else context.new_page()
        
        # Initialize detector
        detector = MinesDetector(page)
        
        try:
            # Navigate to the game
            print("🔄 Navigating to mines game...")
            detector.mines_page.navigate()
            time.sleep(3)
            
            # Run detection session
            detector.run_detection_session(num_games=5)
            
        except Exception as e:
            print(f"❌ Error: {e}")
        
        finally:
            context.close()
            browser.close()

if __name__ == "__main__":
    main() 