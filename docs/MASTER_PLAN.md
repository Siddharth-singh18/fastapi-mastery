# FastAPI Mastery — AI Backend Engineering

## Goal and scope
Learn independently from zero to production-oriented FastAPI for software and AI engineering. Use Hinglish explanations, English code and technical terms. Prioritize understanding over copy-paste. No Docker, database or external AI services until relevant. Python 3.12, uv, Pydantic v2, existing src package. Estimated 8–12 weeks at 2–3 hours/day, adjustable; mastery depends on practice. No paid API required for core exercises. Optional provider/GPU exercises depend on access.

## Teaching contract
For every lesson: explain what, why, internals and Express comparison where useful; give a small runnable example with file path and commands; explain line by line, request/response and failure cases; assign independent exercises with acceptance criteria; review user's actual code, give hints before full assignment solutions unless requested; test normal and edge cases; ask short interview questions; update progress after meaningful work. Do not mark runtime tests passed without evidence. Do not jump modules or redesign the project silently. Distinguish demo shortcuts from production practices. Keep examples small, then refactor. Use official docs for version-sensitive behavior. User writes code; assistant teaches and reviews.

## Current environment
Project: ~/Dev/fastapi-mastery (physical path reported under ~/Development/fastapi-mastery). Ubuntu, zsh. uv 0.12.9; Python 3.12.14; FastAPI 0.166.0; Pydantic 2.14.4; Uvicorn 0.56.0 (versions from user terminal). Existing pyproject.toml, uv.lock, .python-version, .venv, src/fastapi_mastery package. Expected application file src/fastapi_mastery/main.py; confirm if needed. Run `uv run uvicorn fastapi_mastery.main:app --reload`. Keep existing package structure. Do not reinstall dependencies already present. Git initialized. No Docker needed now.

## Curriculum and acceptance gates
Each numbered module includes practical output and a gate. Modules are sequential by default; revisit earlier concepts when needed.

### Phase A — Foundations (week 1)
1. Environment: uv init/add/remove/sync/tree/run, lockfile, interpreter pinning, venv, package imports, pyproject, src layout. Gate: explain setup and reproduce environment.
2. Python for FastAPI: functions, dict/list, typing, Optional/union, Annotated, Literal, enums, dataclasses vs Pydantic, decorators, modules, exceptions, context managers, generators, async preview. Gate: typed functions and decorator exercise.
3. HTTP and first app: HTTP request/response, methods, URL, headers, JSON, status codes, REST semantics, ASGI vs WSGI, Uvicorn, Starlette, routing, OpenAPI, Swagger, curl. Gate: five basic routes and actual HTTP checks.
4. Path and query parameters: required/default/nullable, Path/Query/Annotated, bounds, enum, repeated query values, route ordering, filtering, sorting, pagination. Gate: model lookup/filter endpoints with valid and invalid inputs.
5. Request bodies: BaseModel, Field, nested models, lists, defaults/default_factory, field/model validators, strict vs coercion, extra fields, model_dump/model_validate, JSON schema, partial updates and exclude_unset. Gate: validated model creation and invalid request tests.
6. Responses and errors: response_model, output filtering, status codes, JSONResponse, PlainTextResponse, RedirectResponse, FileResponse, headers/cookies, HTTPException, validation errors, custom exception handlers. Gate: correct 201/404/409/422/204 behavior and no secret leakage.
7. CRUD and API design: GET/POST/PUT/PATCH/DELETE, resource IDs, idempotency, in-memory store, pagination, API versioning, OpenAPI metadata, route conflicts. Gate: Project 1 complete with documented tests.

### Phase B — Backend engineering (weeks 2–3)
8. Dependency injection: Depends, Annotated aliases, sub-dependencies, caching per request, yield cleanup, overrides, dependency scopes and error handling. Gate: shared service and test override.
9. Modular architecture: APIRouter, schemas/services/repositories, configuration with pydantic-settings, environment variables, .env.example, import boundaries, app factory where useful. Gate: refactor registry without behavior changes.
10. Async/concurrency: coroutine, event loop, await, sync vs async endpoints, thread pool, blocking I/O, CPU-bound work, asyncio.gather/TaskGroup, timeouts, cancellation, semaphores, backpressure, HTTPX AsyncClient reuse. Gate: compare sequential/concurrent mock upstream calls; explain why async is not CPU parallelism.
11. Middleware and lifecycle: request IDs, timing, CORS/preflight, trusted hosts, lifespan, app.state, resource startup/shutdown, middleware ordering. Gate: lifecycle-managed client and request logging.
12. Testing foundations: pytest, TestClient, HTTPX ASGITransport, lifespan in tests, fixtures, dependency overrides, mocking, unit/integration/contract tests, coverage, Ruff formatting/linting. Gate: automated success/error cases; tests run with uv.
13. Persistence: SQL basics, PostgreSQL, SQLAlchemy 2 ORM, async engine/session, models vs schemas, transactions, rollback, constraints, indexes, relationships, N+1, Alembic migrations, pagination. Gate: durable registry with migration and integration tests. SQLite may be used for introductory exercises; PostgreSQL for realistic integration.
14. Security: password hashing (Argon2), authentication vs authorization, OAuth2 concepts, JWT access/refresh expiry and revocation, RBAC, ownership checks, tenant isolation, CORS vs auth, CSRF for cookie auth, secrets, input limits, HTTPS, SQL injection prevention. Gate: Project 2 with unauthorized/forbidden/cross-user tests. Demo token flow is not a full identity provider.
15. Redis and reliability: cache-aside, TTL, invalidation, rate limiting, idempotency keys, retries with backoff, circuit breaker concepts, upstream errors, connection pooling. Gate: cache and rate-limit exercise with failure tests. Introduce Docker Compose for infrastructure only when useful.

### Phase C — AI engineering (weeks 4–7)
16. Model serving: inference vs training, scikit-learn pipeline, safe trusted artifact loading, model lifecycle, preprocessing/postprocessing, model metadata/version, batch prediction, latency, readiness, memory and concurrency. Gate: Project 3 real small CPU model, tests and metrics. Never load untrusted pickle/joblib artifacts.
17. LLM integration: provider abstraction, mock provider first, async SDK/HTTP client, prompts/messages, model parameters, structured output with Pydantic, token budgets, timeouts/retries, error mapping, API key security, conversation history. Gate: non-streaming chat endpoint with mocked provider tests; optional real provider.
18. Streaming and realtime: StreamingResponse, SSE framing, POST streaming via fetch, disconnect/cancellation, incremental tokens, error events, WebSockets, backpressure, proxy buffering. Gate: streaming chat and disconnect test; Project 4.
19. Files and ingestion: UploadFile, multipart, chunked reads, file size/type limits, safe filenames, PDF text extraction, metadata, object storage concepts, cleanup, malicious file handling. Gate: upload and extraction with failure cases.
20. Embeddings and vector search: chunking, overlap, metadata, cosine similarity, embedding batches, Qdrant or pgvector, filtering, top-k, hybrid search and reranking concepts. Gate: index/search documents with user isolation.
21. RAG: ingestion/retrieval/generation separation, citations, grounded answers, no-answer behavior, prompt injection defense, retrieval evaluation, document deletion/reindexing. Gate: Project 5 with cited answers and evaluation dataset.
22. Agents and tools: typed tool schemas, tool execution loop, bounded steps/time/cost, tool validation, permissions, human approval for consequential actions, state/checkpoints, agent vs deterministic workflow, optional framework and MCP concepts. Gate: constrained read-only tool agent with failure and injection tests.
23. Background processing: BackgroundTasks limitations, durable queues, Celery or equivalent, Redis broker, job IDs/status, retries, idempotent tasks, cancellation, dead-letter concepts, batch ingestion/inference, progress reporting. Gate: restart-resilient ingestion job demo and duplicate-delivery handling.

### Phase D — Production (weeks 8–10+)
24. Observability and AI evaluation: structured logs, request IDs, metrics, tracing/OpenTelemetry, latency percentiles, token/cost tracking, redaction, retrieval quality, golden datasets, regression checks. Gate: instrument endpoints and run evaluation.
25. Docker and deployment: image/container, Dockerfile, uv sync --locked, .dockerignore, non-root, layers, Compose, volumes, networking, secrets, health/readiness, reverse proxy/TLS, worker counts, CI/CD, migrations, rollback. Gate: clean build and deployment smoke test. No cloud spending without user choice.
26. Scaling and performance: load tests, profiling, concurrency limits, worker memory duplication, queues, CPU/GPU inference, batching, autoscaling, external inference services, database pools, graceful shutdown. Gate: benchmark and explain bottlenecks; GPU optional.
27. Production security and resilience: threat model, dependency audit, SSRF prevention, prompt injection, tenant isolation, quotas, backup/restore, data retention, incident handling. Gate: security checklist and failure drills.
28. Capstone and interviews: architecture, ADRs, API docs, tests, CI, deployment, README, demo, tradeoffs, system design and interview practice. Gate: independently explain and extend Project 6.

## Projects and deliverables
| Project | Core deliverable | Acceptance criteria |
|---|---|---|
| 1 AI Model Registry | In-memory CRUD API | validated create/update, lookup/filter, errors, Swagger, automated tests when testing module reached |
| 2 User Management | Persistent authenticated API | migrations, hashed passwords, ownership/RBAC, tests |
| 3 ML Inference | CPU sentiment/classification API | real trained model, lifespan loading, prediction/batch, readiness, model version, tests |
| 4 AI Chat | LLM backend | provider adapter, conversation history, structured output, streaming, mock tests |
| 5 Document RAG | Upload/index/query service | chunking, embeddings, retrieval, citations, tenant isolation, evaluation |
| 6 AI Workspace | Full-stack AI SaaS capstone | auth, RAG, bounded agent, durable jobs, observability, CI, deployment, optional Next.js UI |

## Project 1 immediate specification
Use existing main.py first, then refactor. Model fields: id (positive integer), name (nonblank), task (classification/generation/embedding), active (bool). Start with three sample records. GET /, /health, /about, /models; GET /models/{model_id}; GET /models?task=classification&active=true&limit=10&offset=0; POST /models; PUT/PATCH /models/{model_id}; DELETE /models/{model_id}. Choose server-generated IDs for create; 201 creation, 404 missing, 422 invalid, 204 delete. Decide duplicate-name policy explicitly before implementation. In-memory data resets on restart and is not safe shared persistence across workers. Do not implement future endpoints before the corresponding lesson unless experimenting. Tests: valid lookup, invalid ID, missing ID, filters, empty results, invalid payload, update/delete, output shape.

## Reference resources
- https://fastapi.tiangolo.com/
- https://docs.pydantic.dev/
- https://docs.astral.sh/uv/
- https://www.uvicorn.org/
- https://docs.sqlalchemy.org/
- https://docs.pytest.org/

## Completion policy
Progress is evidence-based, not a promise of expertise or employment. The plan is a comprehensive practical scope, not every obscure framework API. Update it when requirements change, with explicit decisions. Keep progress and notes in separate files; do not overwrite existing source code to install these docs.
