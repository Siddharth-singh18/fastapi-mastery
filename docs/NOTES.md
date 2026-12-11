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


## Session 03 — Python Packages and Path Parameters

### Python Package Structure

- A module is generally a Python source file containing definitions and statements.
- A package organizes related modules under an importable namespace.
- `__init__.py` initializes a regular Python package and may be empty.
- Package initialization code normally executes on the first import in a Python process.
- Python caches imported modules in `sys.modules`.
- Namespace packages can exist without `__init__.py`.
- A distribution name may contain hyphens, while ordinary Python import identifiers use valid identifier syntax, such as underscores.
- The src layout separates importable source code from project configuration.
- Absolute imports specify the complete package path.
- Relative imports use dots to identify the current or parent package.

### Uvicorn Application Import

Command:

`uv run uvicorn fastapi_mastery.main:app --reload`

- `fastapi_mastery`: Importable package.
- `main`: Python module.
- `app`: FastAPI application object.
- `--reload`: Development-only automatic reload.

### Path Parameters

- Dynamic route segments are declared using curly braces.
- FastAPI extracts path parameters and passes them to endpoint functions.
- Python type hints describe expected types but do not independently enforce runtime validation.
- FastAPI uses annotations and Pydantic validation to convert and validate request data.
- Invalid path parameters normally produce HTTP 422.
- Endpoint functions are not executed when their request parameter validation fails.

### Annotated and Path

Required imports:

```python
from typing import Annotated
from fastapi import Path
```

Example:

```python
model_id: Annotated[int, Path(gt=0)]
```

Validation constraints:

- `gt`: Greater than.
- `ge`: Greater than or equal to.
- `lt`: Less than.
- `le`: Less than or equal to.
- `min_length`: Minimum string length.
- `max_length`: Maximum string length.
- `pattern`: Regular expression constraint.

### Route Ordering

Declare specific static routes before overlapping dynamic routes.

Example:

- `/models/latest`
- `/models/{model_id}`

Incorrect ordering can cause a static path segment to be captured by a dynamic route and fail validation.

### Single Source of Truth

Maintain one authoritative source of application data.

- Avoid duplicating model names and counts in endpoint responses.
- Return data from the actual model collection.
- Use `len()` to calculate the current record count.
- A database will replace the in-memory collection in later modules.

### Python List Operations

- `items[0]`: First element.
- `items[-1]`: Last element.
- `items[-2]`: Second-last element.
- `len(items)`: Number of elements.
- Negative indexing requires the list to contain enough elements.

### Resource Lookup

- Resource IDs are not equivalent to list indices.
- IDs may become nonsequential after deletions.
- Search using the actual record ID.
- Linear search takes O(n) time and O(1) auxiliary space.
- Dictionary-based lookup and database indexes will be explored when relevant.

### HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 | Successful request |
| 404 | Requested resource does not exist |
| 422 | Request input failed validation |
| 500 | Internal server error |

Basic missing-resource handling:

```python
from fastapi import HTTPException

raise HTTPException(
    status_code=404,
    detail="Model not found"
)
```

### Function Naming

- Use unique and descriptive endpoint function names.
- Reusing a Python function name rebinds that name to the newer function.
- FastAPI may retain the previously registered route handler, but duplicate names make direct imports, testing and debugging confusing.

### Mistake Log

| Mistake | Correction |
|---|---|
| Using Annotated and Path without imports | Import both explicitly |
| Hardcoded model list and count | Read the actual collection and use len() |
| Hardcoded latest model | Access the last list element for this exercise |
| Returning only the requested model ID | Search and return the matching record |
| Referencing an undefined provider variable | Access the provider key of the matching dictionary |
| Duplicate endpoint function names | Use descriptive unique names |
| Treating resource ID as list index | Compare actual IDs |
| Returning HTTP 200 for missing resources | Raise HTTPException with status 404 |

### Interview Questions to Revisit

1. What is the difference between a module and a package?
2. What is the role of `__init__.py`?
3. Why is the src layout useful?
4. How does FastAPI validate path parameters?
5. What is the difference between HTTP 404 and 422?
6. Why should static routes precede overlapping dynamic routes?
7. What is the Single Source of Truth principle?
8. Why should resource IDs not be treated as list indices?
9. What happens when two Python functions have the same name?

## Assignment 02 — Engineering Improvements

### Efficient List Access
- Avoid copying an existing list when direct access is sufficient.
- Python list len() takes O(1) time.
- JSON serialization still requires processing the returned records.

### Empty Collections
- Empty lists are falsy in Python.
- `if not items` checks whether a list is empty.
- Accessing items[-1] on an empty list raises IndexError.

### Resource Lookup
- Compare actual record IDs rather than list indices.
- Return immediately when the matching record is found.
- Raise a missing-resource exception only after searching all records.

### Dictionary Field Extraction
- Access dictionary values using their keys.
- A dictionary key does not automatically create a Python variable.
- Return only the fields required by the endpoint.

### DRY Principle
- DRY stands for Don't Repeat Yourself.
- Extract repeated business logic into reusable helper functions.
- Keep endpoint handlers focused on their specific responsibilities.
- Reusable logic improves maintainability and testability.