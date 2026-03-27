# openenv-code-review

Minimal AI code review environment scaffold with FastAPI endpoints, deterministic grading, and a baseline evaluator.

## Run locally

```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
```

## Endpoints

- `GET /`
- `GET /reset?task=bug_detection`
- `POST /step`
- `GET /state`
- `GET /tasks`
- `GET /grader?task=...&content=...`
- `GET /baseline`
