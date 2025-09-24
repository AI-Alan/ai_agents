import random
import numpy as np
import pickle
from collections import defaultdict


class SimpleMinesSolver:
    def __init__(self, learning_rate=0.1, discount_factor=0.95, exploration_rate=1.0, exploration_decay=0.9995):
        self.q_table = defaultdict(lambda: np.zeros(26))  # 0-24 tiles + 25th index = cashout
        self.learning_rate = learning_rate
        self.discount_factor = discount_factor
        self.exploration_rate = exploration_rate
        self.exploration_decay = exploration_decay
        self.visited_tiles = set()

    def get_state(self, mines_count: int, bet_amount: float, profit_multiplier: float, games_played: int):
        return (mines_count, round(bet_amount, 2), round(profit_multiplier, 1), games_played)

    def choose_action(self, state):
        q_values = self.q_table[state].copy()

        for i in self.visited_tiles:
            q_values[i] = -np.inf  # mask visited tiles

        if random.random() < self.exploration_rate:
            # Exploration
            available_actions = [i for i in range(26) if i not in self.visited_tiles]  # 0-24 tiles + 25 = cashout
            return random.choice(available_actions)
        else:
            # Exploitation
            return int(np.argmax(q_values))

    def update_q_value(self, state, action, reward, next_state, done):
        future = 0 if done else np.max(self.q_table[next_state])
        old_value = self.q_table[state][action]
        self.q_table[state][action] = (1 - self.learning_rate) * old_value + self.learning_rate * (reward + self.discount_factor * future)

        if done:
            self.exploration_rate *= self.exploration_decay

    def reset_round(self):
        self.visited_tiles.clear()

    def record_tile(self, tile):
        self.visited_tiles.add(tile)

    def save(self, path="q_table.pkl"):
        with open(path, "wb") as f:
            pickle.dump(dict(self.q_table), f)

    def load(self, path="q_table.pkl"):
        with open(path, "rb") as f:
            data = pickle.load(f)
            self.q_table = defaultdict(lambda: np.zeros(26), data)
