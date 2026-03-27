from fastapi import FastAPI

from env.environment import CodeReviewEnv
from env.models import Action

app = FastAPI()
env = CodeReviewEnv()


@app.get("/")
def root():
    return {"status": "running"}


@app.get("/reset")
def reset(task: str = "bug_detection"):
    return env.reset(task)


@app.post("/step")
def step(action: Action):
    obs, reward, done, info = env.step(action)
    return {
        "observation": obs,
        "reward": reward,
        "done": done,
        "info": info,
    }


@app.get("/state")
def state():
    return env.state()


@app.get("/tasks")
def tasks():
    return list(["bug_detection", "code_improvement", "full_code_review"])


@app.get("/grader")
def grader(task: str, content: str):
    from env.grader import grade

    return {"score": grade(task, content)}


@app.get("/baseline")
def baseline():
    from baseline import run_baseline

    return run_baseline()
