TASKS = {
    "bug_detection": {
        "code": "def add(a,b): return a-b",
        "expected": ["a-b", "subtract"],
    },
    "code_improvement": {
        "code": "x=[]\nfor i in range(10): x.append(i)",
        "expected": ["list comprehension"],
    },
    "full_code_review": {
        "code": "def login(p):\n    if p=='1234': return True",
        "expected": ["security", "hardcoded", "password"],
    },
}
