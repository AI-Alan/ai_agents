# tools/heuristics.py
def get_neighbors(pos):
    r, c = pos
    return [(r+i, c+j) for i in [-1,0,1] for j in [-1,0,1] if not (i==0 and j==0)]

def heuristic_move(board):
    for pos, val in board.items():
        if val > 0:
            neighbors = get_neighbors(pos)
            hidden = [n for n in neighbors if board.get(n) == -1]
            mines = [n for n in neighbors if board.get(n) == -9]
            if len(hidden) > 0:
                if len(hidden) + len(mines) == val:
                    return ("mark", hidden[0])
                if len(mines) == val:
                    return ("click", hidden[0])
    return None
