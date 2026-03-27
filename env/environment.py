from env.grader import grade
from env.models import Action, Observation
from env.tasks import TASKS


class CodeReviewEnv:
    def __init__(self):
        self.task = None
        self.code = None
        self.history = []
        self.steps = 0

    def reset(self, task="bug_detection"):
        self.task = task
        self.code = TASKS[task]["code"]
        self.history = []
        self.steps = 0

        return Observation(task=self.task, code=self.code, history=self.history)

    def step(self, action: Action):
        self.steps += 1

        reward = grade(self.task, action.content)
        done = reward >= 1.0 or self.steps >= 3

        self.history.append(action.content)

        return (
            Observation(task=self.task, code=self.code, history=self.history),
            reward,
            done,
            {},
        )

    def state(self):
        return {
            "task": self.task,
            "code": self.code,
            "history": self.history,
        }
