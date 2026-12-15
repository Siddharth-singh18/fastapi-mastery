# AI Engineering & Production Backend Mastery — v2

## Goal and scope
Learn independently through practical FastAPI, LLM engineering, LangChain, RAG, LangGraph and production AI systems. Estimated 16–24 weeks at 2–3 hours/day, adjustable; no mastery guarantee. Mock providers and local CPU exercises first; real APIs/GPU optional. No unnecessary infrastructure or paid services without agreement.

## Teaching contract
For every lesson: explain what, why, internals and Express comparison where useful; give a small runnable example with file path and commands; explain line by line, request/response and failure cases; assign independent exercises with acceptance criteria; review user's actual code, give hints before full assignment solutions unless requested; test normal and edge cases; ask short interview questions; update progress after meaningful work. Do not mark runtime tests passed without evidence. Do not jump modules or redesign the project silently. Distinguish demo shortcuts from production practices. Keep examples small, then refactor. Use official docs for version-sensitive behavior. User writes code; assistant teaches and reviews.

After EVERY lesson provide ready-to-append NOTES.md content: definitions, why, internals, syntax, runnable examples, request/response, pitfalls, engineering tradeoffs and interview questions with answers. Use Hinglish explanations and English code/technical terms. Update PROGRESS.md after meaningful checkpoints with evidence, exact next action and unresolved issues. Keep MASTER_PLAN.md stable unless scope changes. Never claim local files were edited or tests passed without evidence. Verify version-sensitive framework APIs against official documentation when teaching; pin compatible dependencies and avoid deprecated tutorials.

## Current environment
Project: ~/Dev/fastapi-mastery (physical path reported under ~/Development/fastapi-mastery). Ubuntu, zsh. uv 0.12.9; Python 3.12.14; FastAPI 0.166.0; Pydantic 2.14.4; Uvicorn 0.56.0 (versions from user terminal). Existing pyproject.toml, uv.lock, .python-version, .venv, src/fastapi_mastery package. Expected application file src/fastapi_mastery/main.py; confirm if needed. Run `uv run uvicorn fastapi_mastery.main:app --reload`. Keep existing package structure. Do not reinstall dependencies already present. Git initialized. No Docker needed now.

## Curriculum and acceptance gates

### Phase A — Foundations 
1. Environment: uv init/add/remove/sync/tree/run, lockfile, interpreter pinning, venv, package imports, pyproject, src layout. Gate: explain setup and reproduce environment.
2. Python for FastAPI: functions, dict/list, typing, Optional/union, Annotated, Literal, enums, dataclasses vs Pydantic, decorators, modules, exceptions, context managers, generators, async preview. Gate: typed functions and decorator exercise.
3. HTTP and first app: HTTP request/response, methods, URL, headers, JSON, status codes, REST semantics, ASGI vs WSGI, Uvicorn, Starlette, routing, OpenAPI, Swagger, curl. Gate: five basic routes and actual HTTP checks.
4. Path and query parameters: required/default/nullable, Path/Query/Annotated, bounds, enum, repeated query values, route ordering, filtering, sorting, pagination. Gate: model lookup/filter endpoints with valid and invalid inputs.
5. Request bodies: BaseModel, Field, nested models, lists, defaults/default_factory, field/model validators, strict vs coercion, extra fields, model_dump/model_validate, JSON schema, partial updates and exclude_unset. Gate: validated model creation and invalid request tests.
6. Responses and errors: response_model, output filtering, status codes, JSONResponse, PlainTextResponse, RedirectResponse, FileResponse, headers/cookies, HTTPException, validation errors, custom exception handlers. Gate: correct 201/404/409/422/204 behavior and no secret leakage.
7. CRUD and API design: GET/POST/PUT/PATCH/DELETE, resource IDs, idempotency, in-memory store, pagination, API versioning, OpenAPI metadata, route conflicts. Gate: Project 1 complete with documented tests.

### Phase B — Backend engineering 
8. Dependency injection: Depends, Annotated aliases, sub-dependencies, caching per request, yield cleanup, overrides, dependency scopes and error handling. Gate: shared service and test override.
9. Modular architecture: APIRouter, schemas/services/repositories, configuration with pydantic-settings, environment variables, .env.example, import boundaries, app factory where useful. Gate: refactor registry without behavior changes.
10. Async/concurrency: coroutine, event loop, await, sync vs async endpoints, thread pool, blocking I/O, CPU-bound work, asyncio.gather/TaskGroup, timeouts, cancellation, semaphores, backpressure, HTTPX AsyncClient reuse. Gate: compare sequential/concurrent mock upstream calls; explain why async is not CPU parallelism.
11. Middleware and lifecycle: request IDs, timing, CORS/preflight, trusted hosts, lifespan, app.state, resource startup/shutdown, middleware ordering. Gate: lifecycle-managed client and request logging.
12. Testing foundations: pytest, TestClient, HTTPX ASGITransport, lifespan in tests, fixtures, dependency overrides, mocking, unit/integration/contract tests, coverage, Ruff formatting/linting. Gate: automated success/error cases; tests run with uv.
13. Persistence: SQL basics, PostgreSQL, SQLAlchemy 2 ORM, async engine/session, models vs schemas, transactions, rollback, constraints, indexes, relationships, N+1, Alembic migrations, pagination. Gate: durable registry with migration and integration tests. SQLite may be used for introductory exercises; PostgreSQL for realistic integration.
14. Security: password hashing (Argon2), authentication vs authorization, OAuth2 concepts, JWT access/refresh expiry and revocation, RBAC, ownership checks, tenant isolation, CORS vs auth, CSRF for cookie auth, secrets, input limits, HTTPS, SQL injection prevention. Gate: Project 2 with unauthorized/forbidden/cross-user tests. Demo token flow is not a full identity provider.
15. Redis and reliability: cache-aside, TTL, invalidation, rate limiting, idempotency keys, retries with backoff, circuit breaker concepts, upstream errors, connection pooling. Gate: cache and rate-limit exercise with failure tests. Introduce Docker Compose for infrastructure only when useful.

### Phase C — LLM engineering
16. ML serving: inference vs training, scikit-learn pipeline, trusted artifact loading, lifecycle, preprocessing, batching, versioning, readiness and latency. Gate: tested CPU inference API; never load untrusted pickle/joblib.
17. LLM foundations: transformers, attention intuition, tokenization, context windows, decoding, temperature, top-p, hallucinations, model selection and cost. Lab: compare prompts and token budgets.
18. Native LLM APIs: messages, async SDK/HTTP, provider abstraction, mock provider first, secrets, timeouts, retries, error mapping. Gate: tested chat API.
19. Prompt engineering and structured output: instruction hierarchy, few-shot, templates, JSON schemas, Pydantic validation, malformed output recovery. Gate: structured extraction with failure tests.
20. Streaming and conversation: SSE, StreamingResponse, fetch, WebSockets, cancellation, backpressure, proxy buffering, history and context trimming. Gate: streaming chat with disconnect test.
21. Native tool calling: typed schemas, tool dispatch, argument validation, bounded loops, permissions and approval. Gate: read-only tool agent without a framework.

### Phase D — LangChain mastery
22. Setup and architecture: core versus integrations, compatible pinned versions, model adapters, messages and invoke/ainvoke/batch/stream. Gate: same chat through native SDK and LangChain.
23. Prompts and output: ChatPromptTemplate, placeholders, message history, structured output and parsers. Gate: validated extraction pipeline.
24. Runnables and LCEL: composition, RunnableLambda, parallel branches, passthrough, config, batching, streaming and failure handling. Gate: tested composed workflow; distinguish LCEL from agent orchestration.
25. Tools: typed tools, descriptions, binding, tool results, error handling, mock tools and permission boundaries. Gate: safe calculator/document metadata tools.
26. Agents: current supported agent API, model/tool loop, middleware, structured responses, step/time/cost limits and approval. Gate: bounded research assistant with mocked tests.
27. Conversation and integration: short-term state, history trimming/summarization, persistence concepts, callbacks/tracing, FastAPI integration, framework tradeoffs. Gate: streaming LangChain assistant with isolated sessions.

### Phase E — RAG engineering
28. Ingestion: UploadFile, multipart, chunked reads, safe filenames, size/type limits, PDF/text extraction, metadata, object storage, cleanup and malicious files. Gate: safe upload API.
29. Chunking: fixed, recursive, token-aware, semantic and structure-aware splitting; overlap, parent/child chunks, tables and metadata. Gate: compare chunking on a small corpus.
30. Embeddings: dense/sparse concepts, cosine/dot/Euclidean similarity, normalization, batching, local embeddings, model/version compatibility. Gate: implement small semantic search without a framework.
31. Vector databases: Qdrant or pgvector as primary, indexing, approximate nearest neighbors, metadata filters, upserts, deletes and tenant isolation. Gate: persistent filtered search; compare alternatives conceptually.
32. Baseline RAG: ingestion/retrieval/generation separation, LangChain loaders/splitters/retrievers, context assembly, citations, no-answer behavior. Gate: cited PDF Q&A API.
33. Advanced retrieval: BM25, hybrid retrieval, rank fusion, reranking, query rewriting, multi-query, contextual compression and parent-document retrieval. Gate: compare baseline versus enhanced retrieval.
34. Advanced RAG workflows: routing, multi-hop retrieval, corrective/adaptive retrieval, verification, context budgets, reindexing and document deletion. Gate: bounded retrieval workflow with fallback and provenance.
35. RAG evaluation: labeled queries, recall@k, precision@k, MRR, groundedness, answer correctness, citation accuracy, latency/cost, prompt injection tests. Gate: reproducible evaluation report and regression dataset.

### Phase F — LangGraph and agentic AI
36. Graph foundations: StateGraph, typed state, nodes, edges, START/END, compile, invoke and graph visualization. Gate: deterministic graph.
37. Routing and state: conditional edges, reducers, state updates, loops, termination, recursion limits and error paths. Gate: routed assistant with bounded retries.
38. Tools in graphs: tool nodes, model routing, validation, permissions, structured output and agent versus workflow. Gate: tested tool graph.
39. Persistence and memory: checkpointers, thread IDs, short/long-term memory, stores, isolation, replay and durable execution constraints. Gate: resume a persisted conversation.
40. Human-in-the-loop: interrupts, resume, approval/edit/reject, side-effect idempotency and audit trails. Gate: approval-gated tool workflow.
41. Streaming and concurrency: graph event streaming, parallel branches, reducers, subgraphs, cancellation, retries and observability. Gate: FastAPI streaming graph with failure tests.
42. Multi-agent and agentic RAG: supervisor/router, specialist handoffs, shared versus isolated state, retrieval grading, bounded correction and comparison with single-agent baseline. Gate: agentic RAG graph with measured benefit.
43. MCP: client/server concepts, tools/resources/prompts, transport, schema discovery, authentication and trust boundaries. Gate: local read-only MCP tool integration with validation and tests.

### Phase G — Production AI engineering
44. Background processing: BackgroundTasks limitations, Celery or equivalent, Redis broker, job IDs/status, retries, idempotency, cancellation, dead-letter concepts, batch ingestion/inference. Gate: restart-resilient job demo.
45. Evals and observability: structured logs, request IDs, metrics, OpenTelemetry, LangSmith or local tracing, golden datasets, tool/trajectory evals, judge calibration, token/cost and latency percentiles. Gate: regression suite and trace report.
46. AI security: threat model, prompt injection, untrusted retrieval/tool output, SSRF, secrets, dependency audit, tenant isolation, output validation, quotas and audit logs. Gate: adversarial tests and security checklist.
47. Docker and deployment: Dockerfile, uv sync --locked, non-root, layers, Compose, networking, volumes, TLS, reverse proxy, health/readiness, CI/CD, migrations and rollback. Gate: clean build and deployment smoke test.
48. Scaling: load testing, profiling, workers, memory duplication, concurrency limits, CPU/GPU batching, external inference, queues, pools, graceful shutdown and autoscaling. Gate: benchmark and bottleneck report.
49. Reliability and operations: backup/restore, retention, incident handling, provider outages, fallback, circuit breakers, budgets, evaluation gates and recovery drills. Gate: documented failure and recovery tests.

### Phase H — Capstone
50. Build and explain an AI workspace: Next.js optional UI, FastAPI, PostgreSQL, Redis jobs, LangChain, LangGraph, cited RAG, evaluations, authorization, approval gates, observability, CI/CD and deployment. Gate: independently extend the system, demonstrate tests, architecture/ADRs, README, demo, tradeoffs and interview explanations.

## Practical projects
| Project | Deliverable | Gate |
|---|---|---|
| 1 | AI Model Registry | Validated CRUD, lookup, filtering, sorting, pagination |
| 2 | Authenticated backend | PostgreSQL, migrations, auth, RBAC, isolation, tests |
| 3 | ML inference API | Real CPU model, lifecycle, batch, metrics |
| 4 | LLM chat backend | Native SDK, streaming, structured output, mocks |
| 5 | LangChain assistant | LCEL, tools, memory, bounded agents |
| 6 | Document intelligence RAG | Cited answers, hybrid retrieval, evaluation |
| 7 | LangGraph agentic workflow | Persistence, approval, tools, agentic RAG, MCP |
| 8 | AI Workspace capstone | Integrated production AI platform with security, evals, deployment |

## Current checkpoint and migration
- Modules 1–15 retain original numbering. Do not restart.
- Module 1 complete; Module 2 partial; Module 3 code reviewed, HTTP runtime checks pending.
- Module 4 path parameters covered; corrected Assignment 02 reference provided; local verification pending. Enum, Literal, query parameters, list comprehension and filtering explained. Assignment 03 implementation/review pending; repeated query values, sorting and pagination remain.
- Continue with Assignment 03 in existing main.py. Preserve four sample records (GPT, Gemini, Llama, BERT), id/name/provider/task. Add active later explicitly; preserve current task values until schema decision. Missing lookup returns 404; empty filtered collection returns 200. Later CRUD uses server-generated IDs, 201/204 and explicit duplicate policy. In-memory state is not durable or shared across workers.
- No new dependencies or repo restructuring for current assignment. Future project boundaries decided when relevant.
- Prior progress notes remain historical; append migration checkpoint rather than deleting history.

## References
- https://fastapi.tiangolo.com/
- https://docs.pydantic.dev/
- https://docs.astral.sh/uv/
- https://www.uvicorn.org/
- https://docs.sqlalchemy.org/
- https://docs.pytest.org/
- https://docs.langchain.com/
- https://qdrant.tech/documentation/
- https://modelcontextprotocol.io/

## Completion policy
Progress is evidence-based. Each module requires practical output and its acceptance gate. The curriculum covers practical engineering, not every framework API or a guarantee of employment.
