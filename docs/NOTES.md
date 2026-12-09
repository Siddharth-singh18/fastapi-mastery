# Learning notes
## Current concepts
- uv manages Python versions, packages and project environments; uv.lock locks resolved dependencies.
- FastAPI is the framework; Uvicorn is the ASGI server; Starlette supplies web primitives; Pydantic validates and serializes typed data.
- A route decorator registers a handler. Returning a dict produces JSON; returning a string normally produces a JSON string, not plain text.
- `requires-python` declares compatibility; `.python-version` selects a preferred interpreter; `.venv` is the actual environment.
- Docker is deferred until relevant; no need to add it to learn basic FastAPI.

## Mistake log
- `python` not found in shell: system uses `python3`; use `uv run python` for the project.
- src package layout: use `fastapi_mastery.main:app` rather than `main:app` if application is in the package.

## Add notes after each session
Concept | Why | Example | Common mistake | Interview question
