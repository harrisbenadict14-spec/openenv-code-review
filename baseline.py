import requests

BASE = "http://localhost:8000"


def run_baseline():
    scores = {}

    tasks = ["bug_detection", "code_improvement", "full_code_review"]

    for task in tasks:
        requests.get(f"{BASE}/reset?task={task}")

        action = {
            "action_type": "comment",
            "content": "This code has a bug or issue",
        }

        res = requests.post(f"{BASE}/step", json=action)
        scores[task] = res.json()["reward"]

    return scores
