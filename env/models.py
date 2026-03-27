from typing import List

from pydantic import BaseModel


class Observation(BaseModel):
    task: str
    code: str
    history: List[str]


class Action(BaseModel):
    action_type: str  # comment, fix, approve
    content: str


class StepResponse(BaseModel):
    observation: Observation
    reward: float
    done: bool
    info: dict
