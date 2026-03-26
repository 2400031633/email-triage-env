import json
from typing import Dict

class EmailEnv:

    def __init__(self, data_path, mode="medium"):
        with open(data_path, 'r') as f:
            self.emails = json.load(f)
        self.index = 0
        self.mode = mode  # easy / medium / hard

    def reset(self):
        self.index = 0
        return self.emails[self.index]

    def state(self):
        return self.emails[self.index]

    def step(self, action: str):
        current = self.emails[self.index]

        reward = self.get_reward(current, action)

        self.index += 1
        done = self.index >= len(self.emails)

        next_state = None if done else self.emails[self.index]

        return next_state, reward, done, {}

    def get_reward(self, email: Dict, action: str):
        correct = email["label"]

        # 🟢 EASY MODE
        if self.mode == "easy":
            if (action == "spam" and correct == "spam") or \
               (action == "not_spam" and correct != "spam"):
                return 1.0
            else:
                return -0.5

        # 🟡 MEDIUM MODE
        elif self.mode == "medium":
            if action == correct:
                return 1.0
            else:
                return -0.5

        # 🔴 HARD MODE
        elif self.mode == "hard":
            if action == correct:
                return 1.0
            elif action in ["reply", "ignore", "forward"]:
                return 0.2  # partial credit
            else:
                return -1.0

        # fallback
        return -0.5