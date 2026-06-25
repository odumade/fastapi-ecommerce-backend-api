# E-Commerce Backend API

A production-ready E-Commerce backend built with **FastAPI**, **PostgreSQL**, **SQLAlchemy**, **Redis**, and **JWT authentication**. Designed step-by-step.

## Tech Stack

- **FastAPI** — async web framework with auto-generated OpenAPI docs
- **PostgreSQL + SQLAlchemy + Alembic** — database and migrations
- **Redis** — caching and session support
- **JWT + RBAC** — authentication and role-based access control
- **uv** — dependency and environment management
- **Docker + Kubernetes + GitHub Actions** — deployment and CI/CD

## Phase 0 — Current Status

Phase 0 (Project Bootstrap) is complete:

- [x] uv project initialized with dependencies
- [x] FastAPI app factory with lifespan events
- [x] Environment-based configuration (`pydantic-settings`)
- [x] Structured logging (readable in dev, JSON in production)
- [x] Global exception handlers with consistent error responses
- [x] Health check endpoint at `GET /api/v1/health`
- [x] OpenAPI docs at `/docs` and `/redoc`
- [x] Initial test suite

## Quick Start

### Prerequisites

- [uv](https://docs.astral.sh/uv/) installed
- Python 3.12+

### Setup

```bash
# Clone and enter the project
cd ecommerce-api-backend

# Install dependencies
uv sync

# Copy environment file and adjust values
cp .env.example .env   # Linux/macOS
copy .env.example .env  # Windows

# Run the development server
uv run uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Verify

| URL | Description |
|-----|-------------|
| http://localhost:8000/api/v1/health | Health check |
| http://localhost:8000/docs | Swagger UI |
| http://localhost:8000/redoc | ReDoc |

### Run Tests

```bash
uv run pytest -v
```

### Lint

```bash
uv run ruff check .
uv run ruff format .
```

## Project Structure

```
app/
├── main.py              # FastAPI app factory
├── core/
│   ├── config.py        # Environment settings
│   ├── logging.py       # Structured logging
│   └── exceptions.py    # Error handling
└── api/
    └── v1/
        ├── router.py    # Route aggregator
        └── health.py    # Health check
tests/
├── conftest.py
├── test_health.py
└── test_exceptions.py
```

## API Versioning

All endpoints are prefixed with `/api/v1/`. Future breaking changes will be introduced under `/api/v2/`.

## Next Phase

**Phase 1 — Database & Migrations**: Connect PostgreSQL and Redis, set up SQLAlchemy, initialize Alembic, and add Docker Compose for local development.

## License

MIT
