# realtime_mine_detector.py
from pages.MinesPage import MinesPage
import time
from typing import Dict, List, Tuple, Set
import json

class RealtimeMineDetector:
    def __init__(self, mines_page: MinesPage):
        self.mines_page = mines_page
        self.detected_mines: Set[Tuple[int, int]] = set()
        self.safe_positions: Set[Tuple[int, int]] = set()
        self.suspicious_positions: Set[Tuple[int, int]] = set()
        self.game_moves: List[Tuple[int, int]] = []
        self.current_game_result = None
        
    def start_new_game(self):
        """Reset detector for a new game."""
        self.detected_mines.clear()
        self.safe_positions.clear()
        self.suspicious_positions.clear()
        self.game_moves.clear()
        self.current_game_result = None
        print("🔄 Mine detector reset for new game")
    
    def analyze_current_board(self) -> Dict[str, List[Tuple[int, int]]]:
        """Analyze the current board and return safe/suspicious positions."""
        board = self.mines_page.get_board_state()
        
        # Find revealed numbers
        revealed_numbers = {}
        for pos, value in board.items():
            if value >= 0 and value <= 8:  # Revealed number
                revealed_numbers[pos] = value
        
        safe_positions = []
        suspicious_positions = []
        
        # Analyze each revealed number
        for (row, col), number in revealed_numbers.items():
            neighbors = self.get_neighbors(row, col)
            hidden_neighbors = []
            mine_neighbors = []
            
            for nr, nc in neighbors:
                if (nr, nc) in board:
                    if board[(nr, nc)] == -1:  # Hidden
                        hidden_neighbors.append((nr, nc))
                    elif board[(nr, nc)] == -9:  # Mine
                        mine_neighbors.append((nr, nc))
            
            # If number equals mine neighbors, all hidden neighbors are safe
            if len(mine_neighbors) == number:
                safe_positions.extend(hidden_neighbors)
            
            # If hidden + mine neighbors equals number, all hidden are mines
            if len(hidden_neighbors) + len(mine_neighbors) == number:
                for nr, nc in hidden_neighbors:
                    self.detected_mines.add((nr, nc))
                    suspicious_positions.append((nr, nc))
        
        return {
            'safe': list(set(safe_positions)),
            'suspicious': list(set(suspicious_positions)),
            'detected_mines': list(self.detected_mines)
        }
    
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
    
    def record_move(self, row: int, col: int, result: str):
        """Record a move and its result for analysis."""
        self.game_moves.append((row, col))
        
        if result in ['mine', 'game_over']:
            # This position has a mine
            self.detected_mines.add((row, col))
            print(f"💣 MINE DETECTED at ({row}, {col})")
        elif result == 'safe':
            # This position is safe
            self.safe_positions.add((row, col))
            print(f"✅ SAFE position at ({row}, {col})")
    
    def get_safe_move_suggestions(self) -> List[Tuple[int, int]]:
        """Get suggestions for safe moves based on current analysis."""
        analysis = self.analyze_current_board()
        board = self.mines_page.get_board_state()
        
        # Get all available positions
        available = []
        for pos, value in board.items():
            if value == -1:  # Hidden
                available.append(pos)
        
        # Filter out detected mines and suspicious positions
        safe_available = []
        for pos in available:
            if pos not in self.detected_mines and pos not in analysis['suspicious']:
                safe_available.append(pos)
        
        # Prioritize positions that are explicitly safe
        prioritized = []
        for pos in analysis['safe']:
            if pos in available:
                prioritized.append(pos)
        
        # Add other safe positions
        for pos in safe_available:
            if pos not in prioritized:
                prioritized.append(pos)
        
        return prioritized
    
    def print_current_analysis(self):
        """Print current mine detection analysis."""
        analysis = self.analyze_current_board()
        board = self.mines_page.get_board_state()
        
        print("\n" + "="*40)
        print("🔍 REAL-TIME MINE DETECTION")
        print("="*40)
        
        # Board visualization
        print("📊 Current Board:")
        for row in range(5):
            row_str = ""
            for col in range(5):
                pos = (row, col)
                if pos in board:
                    value = board[pos]
                    if value == -1:
                        if pos in self.detected_mines:
                            row_str += "💣 "  # Detected mine
                        elif pos in analysis['suspicious']:
                            row_str += "⚠️ "  # Suspicious
                        else:
                            row_str += "⬜ "  # Hidden
                    elif value == -9:
                        row_str += "💥 "  # Mine (hit)
                    else:
                        row_str += f"{value} "  # Number
                else:
                    row_str += "❓ "  # Unknown
            print(f"  {row_str}")
        
        # Analysis results
        print(f"\n💣 Detected mines: {len(analysis['detected_mines'])}")
        if analysis['detected_mines']:
            for pos in analysis['detected_mines']:
                print(f"   - {pos}")
        
        print(f"✅ Safe positions: {len(analysis['safe'])}")
        if analysis['safe']:
            for pos in analysis['safe']:
                print(f"   - {pos}")
        
        print(f"⚠️ Suspicious positions: {len(analysis['suspicious'])}")
        if analysis['suspicious']:
            for pos in analysis['suspicious']:
                print(f"   - {pos}")
        
        # Move suggestions
        suggestions = self.get_safe_move_suggestions()
        print(f"\n🎯 Safe move suggestions: {len(suggestions)}")
        if suggestions:
            for i, pos in enumerate(suggestions[:5]):  # Show top 5
                print(f"   {i+1}. {pos}")
        
        print("="*40)
    
    def save_analysis(self, filename: str = "mine_analysis.json"):
        """Save current analysis to file."""
        analysis = self.analyze_current_board()
        data = {
            'timestamp': time.time(),
            'detected_mines': list(self.detected_mines),
            'safe_positions': list(self.safe_positions),
            'suspicious_positions': list(self.suspicious_positions),
            'game_moves': self.game_moves,
            'current_analysis': analysis
        }
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"💾 Analysis saved to {filename}")

# Integration function for main.py
def create_mine_detector(mines_page: MinesPage) -> RealtimeMineDetector:
    """Create a mine detector instance for use in main.py."""
    return RealtimeMineDetector(mines_page)

# Example usage in main.py:
"""
# In your main.py, add this after creating mines_page:
detector = create_mine_detector(mines_page)

# Before each move, analyze the board:
detector.print_current_analysis()

# After each move, record the result:
detector.record_move(row, col, result)

# Get safe move suggestions:
suggestions = detector.get_safe_move_suggestions()
if suggestions:
    suggested_move = suggestions[0]
    # Use suggested_move for your next move
""" 