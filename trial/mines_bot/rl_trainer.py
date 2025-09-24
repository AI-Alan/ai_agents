# agents/rl_trainer.py
import random
import numpy as np

class RLTrainer:
    def __init__(self, alpha=0.1, gamma=0.9, epsilon=0.2):
        self.q_table = {}
        self.alpha = alpha
        self.gamma = gamma
        self.epsilon = epsilon

    def state_key(self, board):
        return str(sorted(board.items()))

    def choose_action(self, state, actions):
        if random.random() < self.epsilon or state not in self.q_table:
            return random.choice(actions)
        return max(self.q_table[state], key=self.q_table[state].get)

    def update_q(self, state, action, reward, next_state):
        state_q = self.q_table.setdefault(state, {})
        state_q.setdefault(action, 0)
        next_max = max(self.q_table.get(next_state, {}).values(), default=0)
        state_q[action] += self.alpha * (reward + self.gamma * next_max - state_q[action])
