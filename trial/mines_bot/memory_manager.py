# memory_manager.py
from tinydb import TinyDB

class MemoryManager:
    def __init__(self, db_path="mines_memory.json", pattern_path="patterns.json", prompt_path="prompts.json"):
        self.db = TinyDB(db_path)
        self.patterns_db = TinyDB(pattern_path)
        self.prompt_db = TinyDB(prompt_path)

    def save_game(self, board, move, outcome):
        self.db.insert({"board": board, "move": move, "outcome": outcome})

    def get_recent_games(self, n=20):
        return self.db.all()[-n:]

    def save_patterns(self, patterns):
        self.patterns_db.truncate()
        for p in patterns:
            self.patterns_db.insert({"rule": p})

    def get_patterns(self):
        return [p["rule"] for p in self.patterns_db.all()]

    def save_prompt(self, new_prompt):
        self.prompt_db.truncate()
        self.prompt_db.insert({"prompt": new_prompt})

    def get_prompt(self):
        data = self.prompt_db.all()
        return data[0]["prompt"] if data else None
