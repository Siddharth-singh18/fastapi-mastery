# Progress checkpoint
Last checkpoint: after first basic routing assignment.

## Verified from terminal
- uv 0.12.9; Python 3.12.14 selected; FastAPI 0.166.0, Pydantic 2.14.4, Uvicorn 0.56.0 installed.
- Project initialized, .venv and uv.lock created, src layout, Git initialized.

## Code submitted and reviewed (runtime not yet verified)
```python
from fastapi import FastAPI
app=FastAPI()

@app.get("/")
def root():
    return {"message":"hello fastapi"}

@app.get("/sid")
def sid():
    return "hello sid"

@app.get("/health")
def health():
    return {"status":"healthy"}

@app.get("/about")
def about():
    return {"name":"Siddharth Singh", "role":"Aspiring AI Engineer", "learning":"FastAPI"}

@app.get("/models")
def models():
    return {"models":["GPT","Gemini","Llama"],"total":3}
```
- Basic routes correct on review. /sid returns JSON string by default. Formatting can improve later.
- Module 1 complete. Module 2 introduced (decorators, package structure); deeper Python concepts pending as needed. Module 3 code complete, runtime and HTTP checks pending. Modules 4–28 pending.

## Next action
1. Run `uv run uvicorn fastapi_mastery.main:app --reload` from project root (confirm actual file path if import fails).
2. Test /, /sid, /health, /about, /models and /docs using browser or curl. Example `curl -i http://127.0.0.1:8000/models`.
3. Begin Module 4: path parameters, type hints, validation, route ordering, then query parameters. Start with GET /models/{model_id}; use structured sample data and explain 422 vs 404. User writes assignment after a small example.

## Session update template
- Date / module:
- Concepts explained:
- Files changed:
- User code reviewed:
- Commands/tests actually run and results:
- Errors and fixes:
- Decisions and reasons:
- Pending tasks / exact next step:
- Questions to revisit:


## Checkpoint 02 — Basic Routing and Git Setup

**Date:** 10 December 2026

### Completed

- Initialized FastAPI project using uv.
- Configured Python 3.12.14.
- Installed FastAPI 0.166.0, Pydantic and Uvicorn.
- Understood pyproject.toml, uv.lock and virtual environments.
- Understood Python decorators and basic FastAPI routing.
- Understood the basic HTTP request-response lifecycle.
- Implemented the first FastAPI application.
- Completed Assignment 01 — Basic Routing.
- Organized learning documentation inside the docs/ directory.
- Renamed the Git branch from master to main.
- Committed initial project files and documentation.
- Understood Git staging, tracking and .gitignore.
- Understood sensitive files, environment variables and dependency isolation.

### Implemented Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | / | Welcome message |
| GET | /sid | String response |
| GET | /health | Application health status |
| GET | /about | Developer information |
| GET | /models | Static AI model list |

### Current Project State

- Source directory: src/fastapi_mastery/
- Application entry point: src/fastapi_mastery/main.py
- Documentation directory: docs/
- Git branch: main
- Last verified Git status: working tree clean
- Database: Not introduced
- Docker: Not introduced
- External AI services: Not introduced

### Verification Status

- Environment setup: Verified
- Basic routing assignment: Code reviewed successfully
- Runtime endpoint testing: Pending confirmation
- Additional .gitignore rules for secrets and testing: Pending confirmation
- Tracked file inspection using git ls-files: Pending

### Next Learning Steps

1. Understand the src-based Python project structure.
2. Understand Python packages and modules.
3. Understand the purpose of __init__.py.
4. Understand absolute and relative imports.
5. Complete runtime endpoint verification.
6. Begin Module 4 — Path and Query Parameters.

### Learning Rules

- Follow MASTER_PLAN.md as the primary curriculum.
- Explain concepts in Hinglish with practical examples.
- Explain internal working and engineering reasoning.
- Compare Python concepts with JavaScript and Node.js when helpful.
- Provide assignments for independent implementation.
- Review submitted code before advancing.
- Update PROGRESS.md and NOTES.md after meaningful learning checkpoints.
- Avoid introducing unnecessary infrastructure before fundamentals are clear.

## Checkpoint 03 — Python Packages and Path Parameters

**Date:** 11 December 2026

**Current module:** Module 4 — Path and Query Parameters

**Status:** In progress

### Concepts Covered

- Python modules and packages.
- Purpose of the src-based project layout.
- Distribution names versus importable package names.
- Role of `__init__.py` and package initialization.
- Regular packages and implicit namespace packages.
- Absolute and relative imports.
- Uvicorn application import syntax.
- Static versus dynamic API routes.
- Path parameters and Python type hints.
- Automatic type conversion and request validation.
- Annotated and FastAPI Path validation.
- Numeric and string validation constraints.
- Multiple path parameters.
- Route ordering and overlapping routes.
- Single Source of Truth.
- Python negative indexing.
- Resource IDs versus list indices.
- Linear search for resource lookup.
- Introduction to HTTPException and HTTP 404.
- Difference between HTTP 200, 404, 422 and 500.

### Files Involved

- `src/fastapi_mastery/main.py`
- `docs/MASTER_PLAN.md`
- `docs/PROGRESS.md`
- `docs/NOTES.md`

### Assignment 02 — First Attempt Reviewed

The user created an in-memory AI model list containing GPT, Gemini, Llama and BERT.

Attempted endpoints:

| Method | Endpoint | Status |
|---|---|---|
| GET | /models | Hardcoded response; needs correction |
| GET | /models/latest | Hardcoded response; needs correction |
| GET | /models/{model_id} | Validation syntax present; lookup missing |
| GET | /models/{model_id}/provider | Lookup missing; undefined variable |

### Issues Identified

1. Missing imports for Annotated and Path.
2. Hardcoded model names and total count.
3. Hardcoded latest model response.
4. Model lookup endpoint returns only the supplied ID.
5. Provider endpoint references an undefined variable.
6. Duplicate Python function names.
7. Missing proper 404 handling for nonexistent models.

### Decisions

- Continue using the existing src-based package structure.
- Preserve the current four-record sample dataset during the exercise.
- Use the in-memory ai_models list as the single source of truth.
- Search records by their actual IDs rather than list indices.
- Use list order to represent the latest model for this exercise only.
- Introduce basic HTTPException usage now; cover detailed exception handling in Module 6.
- Keep Docker, databases and external AI services deferred.
- Do not mark Module 4 complete until its remaining concepts and acceptance tests are finished.

### Verification Status

- Environment setup: Verified.
- Git branch main and clean working tree: Previously verified.
- Assignment 01: Code reviewed.
- Assignment 02: First attempt reviewed; corrections pending.
- Runtime endpoint testing: Not yet verified.
- Python package import experiments: Pending confirmation.
- Additional gitignore rules and tracked-file inspection: Pending confirmation.

### Exact Next Steps

1. Fix missing imports.
2. Replace hardcoded model responses with dynamic list access.
3. Implement model lookup using linear search.
4. Implement latest model lookup using negative indexing.
5. Implement provider lookup.
6. Return HTTP 404 for nonexistent models.
7. Use unique descriptive function names.
8. Run Uvicorn and test valid and invalid requests.
9. Submit corrected main.py and test results for review.
10. Continue Module 4 with Enum-based parameters.
11. Learn Query parameters, optional/default values, repeated query values and validation.
12. Implement filtering, searching, sorting and pagination.

### Module Status

- Module 1: Complete.
- Module 2: Partially covered; remaining Python exercises pending.
- Module 3: Basic routing implemented; runtime and remaining HTTP verification pending.
- Module 4: Path parameter theory covered; practical corrections pending.
- Modules 5–28: Not started.

### Assignment 02 — Second Attempt and Correction

**Date:** 11 December 2026

- Added missing imports for Annotated and Path.
- Replaced hardcoded model collection with dynamic list access.
- Implemented latest model lookup using negative indexing.
- Reviewed and corrected unnecessary list copying and manual counting.
- Provided corrected model lookup using linear search.
- Provided corrected provider lookup using dictionary field extraction.
- Introduced HTTPException for missing resources.
- Added empty-list handling to the latest model endpoint.
- Corrected duplicate endpoint function names.
- Introduced the DRY principle and reusable lookup helper functions.
- Explained early returns and why missing-resource exceptions must be raised after completing the search.

**Status:** Corrected reference implementation provided. Local implementation and runtime verification pending.

**Next steps:**
1. Apply the corrected main.py implementation.
2. Run Uvicorn and verify all 13 test cases.
3. Refactor repeated lookup logic into find_model_by_id().
4. Continue Module 4 with Enum-based parameters.
5. Learn query parameters, filtering, sorting and pagination.


## Checkpoint 04 — Curriculum Expansion and Module 4 Continuation

**Date:** 15 December 2026

### Curriculum Update

- Expanded the curriculum from 28 to 50 modules.
- Renamed the curriculum to AI Engineering & Production Backend Mastery.
- Preserved the existing FastAPI and backend engineering modules.
- Added dedicated practical modules for LLM engineering, LangChain, advanced RAG, LangGraph, Agentic AI, MCP, AI evaluation and AI security.
- Expanded the curriculum to eight practical projects.
- Estimated learning duration: 16–24 weeks, adjustable according to progress.

### Updated Learning Rules

- Follow the revised MASTER_PLAN.md.
- Learn concepts through practical implementation and independent coding.
- Understand underlying mechanisms before relying on frameworks.
- Provide detailed, ready-to-append NOTES.md content after every lesson.
- Include syntax, examples, internal working, common mistakes, engineering practices and interview questions in notes.
- Update PROGRESS.md after meaningful checkpoints.
- Verify version-sensitive framework APIs against official documentation.
- Do not mark assignments or runtime tests as passed without evidence.

### Concepts Covered Since Previous Checkpoint

- Python Enum, StrEnum and Literal.
- Enum-based path parameter validation.
- Query parameters and automatic parameter extraction.
- Required, optional, nullable and default parameters.
- Query validation using Annotated and Query.
- Combining path and query parameters.
- Boolean query parameter conversion.
- Python list comprehension.
- Multiple filters and case-insensitive search.
- Empty collection responses versus missing-resource errors.

### Current Learning Status

- Module 1: Complete.
- Module 2: Partially covered.
- Module 3: Basic routing reviewed; runtime verification pending.
- Module 4: In progress.
- Modules 5–50: Not started.

### Pending Tasks

- Confirm Assignment 02 runtime tests.
- Complete and review Assignment 03.
- Implement Provider and ModelTask enums.
- Implement provider and task filtering.
- Implement case-insensitive model name search.
- Validate normal, invalid and empty-result requests.
- Learn repeated query parameters.
- Learn sorting and pagination.
- Complete Module 4 acceptance tests.

### Exact Continuation Point

Continue Module 4 from Assignment 03 — Enum and Query Parameters.

Do not restart the curriculum or introduce new infrastructure at this stage. Continue using the existing src/fastapi_mastery/main.py and four-record AI model dataset.