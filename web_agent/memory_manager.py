# memory_manager.py
from tinydb import TinyDB, Query

class MemoryManager:
    def __init__(self, db_path="agent_memory.json"):
        self.db = TinyDB(db_path)

    def save(self, key, value):
        Memory = Query()
        if self.db.search(Memory.key == key):
            self.db.update({'value': value}, Memory.key == key)
        else:
            self.db.insert({'key': key, 'value': value})

    def get(self, key):
        Memory = Query()
        result = self.db.search(Memory.key == key)
        return result[0]['value'] if result else None
    