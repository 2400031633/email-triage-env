import sys
import os

# Fix import path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from env.email_env import EmailEnv
from grader.grader import grade

# Initialize environment (change mode: easy / medium / hard)
env = EmailEnv("data/emails.json", mode="medium")

state = env.reset()

done = False
total_reward = 0

predictions = []
ground_truth = []

print("Starting Email Triage...\n")

while not done:
    print("Email:", state)

    # 🧠 Smart AI-like logic
    subject = state["subject"].lower()
    body = state["body"].lower()

    spam_keywords = ["free", "win", "offer", "money", "prize", "lottery"]
    work_keywords = ["meeting", "project", "client", "review", "deadline", "code"]

    if any(word in subject or word in body for word in spam_keywords):
        action = "spam"

    elif any(word in subject or word in body for word in work_keywords):
        action = "work"

    else:
        action = "personal"

    print("Action taken:", action)

    # Store predictions
    predictions.append(action)
    ground_truth.append(state["label"])

    next_state, reward, done, _ = env.step(action)

    print("Reward:", reward)
    print("-" * 40)

    total_reward += reward
    state = next_state

# Final evaluation
score = grade(predictions, ground_truth)

print("\nFinal Total Reward:", total_reward)
print("Final Accuracy Score:", score)