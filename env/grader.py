from env.tasks import TASKS


def grade(task: str, content: str) -> float:
    expected_keywords = TASKS[task]["expected"]
    content = content.lower()

    score = 0
    for keyword in expected_keywords:
        if keyword in content:
            score += 1

    return min(score / len(expected_keywords), 1.0)
