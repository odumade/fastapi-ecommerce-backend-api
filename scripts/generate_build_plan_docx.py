"""Generate the E-Commerce Backend API build plan as a Word document."""

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def set_cell_shading(cell, color_hex: str) -> None:
    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), color_hex)
    shading.set(qn("w:val"), "clear")
    cell._tc.get_or_add_tcPr().append(shading)


def add_heading(doc: Document, text: str, level: int = 1) -> None:
    doc.add_heading(text, level=level)


def add_paragraph(doc: Document, text: str, bold: bool = False, italic: bool = False) -> None:
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic


def add_bullets(doc: Document, items: list[str]) -> None:
    for item in items:
        doc.add_paragraph(item, style="List Bullet")


def add_numbered(doc: Document, items: list[str]) -> None:
    for item in items:
        doc.add_paragraph(item, style="List Number")


def add_table(doc: Document, headers: list[str], rows: list[list[str]], header_color: str = "2E5090") -> None:
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = "Table Grid"
    hdr_cells = table.rows[0].cells
    for i, header in enumerate(headers):
        hdr_cells[i].text = header
        set_cell_shading(hdr_cells[i], header_color)
        for paragraph in hdr_cells[i].paragraphs:
            for run in paragraph.runs:
                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
    for row_idx, row_data in enumerate(rows, start=1):
        row_cells = table.rows[row_idx].cells
        for col_idx, cell_text in enumerate(row_data):
            row_cells[col_idx].text = cell_text
    doc.add_paragraph()


def add_code_block(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.25)
    run = p.add_run(text)
    run.font.name = "Consolas"
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(30, 30, 30)


def build_document() -> Document:
    doc = Document()

    # Title
    title = doc.add_heading("E-Commerce Backend API", level=0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle = doc.add_paragraph("Build Plan (Tutorial Style)")
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.runs[0].italic = True
    subtitle.runs[0].font.size = Pt(14)
    doc.add_paragraph()

    # High-Level Vision
    add_heading(doc, "High-Level Vision", 1)
    add_paragraph(
        doc,
        "We will build a versioned REST API (/api/v1/...) with clean/layered architecture, "
        "JWT + RBAC authentication, PostgreSQL as the source of truth, Redis for caching and "
        "background job coordination, Docker Compose for local development, GitHub Actions "
        "for CI/CD, and Kubernetes for deployment.",
    )
    add_bullets(
        doc,
        [
            "Clean / layered architecture (API → Service → Repository → Database)",
            "JWT + RBAC for auth and authorization",
            "PostgreSQL as source of truth, Redis for cache and background coordination",
            "Docker Compose for local dev, GitHub Actions for CI/CD, Kubernetes for deployment",
        ],
    )
    add_paragraph(doc, "The project is organized into 12 teaching modules, each building on the last.", italic=True)
    doc.add_paragraph()

    # Architecture Overview
    add_heading(doc, "Architecture Overview", 1)
    add_paragraph(doc, "The system follows a layered architecture with clear separation of concerns:")
    add_bullets(
        doc,
        [
            "Client Layer: API clients, Postman, or future frontends",
            "API Layer: FastAPI routers (v1), middleware (auth/RBAC/logging), Pydantic schemas",
            "Service Layer: Business logic for users, products, cart, orders, payments, inventory, coupons, search",
            "Data Layer: Repositories, PostgreSQL, Redis",
            "Background Layer: Background tasks and async jobs (e.g., order confirmation emails)",
        ],
    )
    add_paragraph(doc, "Data flows from API clients through routes and middleware into services, which use repositories to access PostgreSQL. Product and search services leverage Redis caching. Order processing integrates payments, inventory, coupons, and background tasks.")
    doc.add_paragraph()

    # Project Structure
    add_heading(doc, "Proposed Project Structure", 1)
    structure = """ecommerce-api-backend/
├── app/
│   ├── main.py                    # FastAPI app factory
│   ├── core/
│   │   ├── config.py              # Pydantic Settings (env-based)
│   │   ├── security.py            # JWT, password hashing
│   │   ├── dependencies.py        # DI: DB session, current user
│   │   ├── exceptions.py          # Custom exceptions
│   │   ├── logging.py             # Structured logging
│   │   └── rbac.py                # Role/permission checks
│   ├── db/
│   │   ├── base.py                # SQLAlchemy Base
│   │   ├── session.py             # Engine + session factory
│   │   └── redis.py               # Redis client
│   ├── models/                    # SQLAlchemy ORM models
│   ├── schemas/                   # Pydantic request/response DTOs
│   ├── repositories/              # DB access only (no business logic)
│   ├── services/                  # Business logic
│   ├── api/v1/                    # Versioned API routes
│   ├── tasks/                     # Background tasks
│   └── utils/
├── alembic/versions/              # Migration files
├── tests/unit/ & tests/integration/
├── docker/                        # Dockerfile, docker-compose.yml
├── k8s/                           # Kubernetes manifests
├── .github/workflows/             # CI/CD pipelines
├── docs/                          # SETUP.md, API.md, DEPLOYMENT.md
├── pyproject.toml                 # uv-managed dependencies
├── alembic.ini
├── .env.example
└── README.md"""
    add_code_block(doc, structure)
    doc.add_paragraph()

    # Phase-by-Phase
    add_heading(doc, "Phase-by-Phase Build Plan", 1)

    phases = [
        (
            "Phase 0 — Project Bootstrap (Foundation)",
            "Runnable empty API with tooling wired up.",
            [
                ("0.1", "Initialize project with uv init, pyproject.toml", "Modern Python packaging with uv"),
                ("0.2", "Add dependencies: FastAPI, SQLAlchemy, Alembic, Redis, JWT libs, pytest", "Dependency groups (dev vs prod)"),
                ("0.3", "Create app/main.py with health check GET /health", "FastAPI app factory pattern"),
                ("0.4", "Add core/config.py using pydantic-settings", "12-factor config from .env"),
                ("0.5", "Add structured logging", "Production observability basics"),
                ("0.6", "Wire global exception handlers", "Consistent API error responses"),
            ],
            "uv run uvicorn app.main:app --reload → Swagger at /docs",
        ),
        (
            "Phase 1 — Database & Migrations",
            "PostgreSQL connected; Alembic ready.",
            [
                ("1.1", "SQLAlchemy engine + session (db/session.py)", "Connection pooling, session lifecycle"),
                ("1.2", "Base model with id, created_at, updated_at", "Shared model conventions"),
                ("1.3", "Initialize Alembic, first migration", "Schema-as-code workflow"),
                ("1.4", "Docker Compose: postgres, redis, api", "Local multi-service dev"),
            ],
            "DB migrations run; app connects to Postgres and Redis.",
        ),
        (
            "Phase 2 — Users & Authentication",
            "Register, login, JWT, RBAC foundation.",
            [
                ("2.1", "User model: email, hashed password, role (customer, admin, staff)", "RBAC data model"),
                ("2.2", "Password hashing (bcrypt/argon2)", "Security basics"),
                ("2.3", "JWT: access token (+ optional refresh)", "Stateless auth"),
                ("2.4", "POST /api/v1/auth/register, POST /api/v1/auth/login", "Auth endpoints"),
                ("2.5", "get_current_user dependency", "FastAPI dependency injection"),
                ("2.6", "RBAC decorators: require_role('admin')", "Authorization vs authentication"),
                ("2.7", "User CRUD (admin-only for list/delete)", "Role-gated endpoints"),
            ],
            "Auth flow works end-to-end; protected routes reject invalid tokens.",
        ),
        (
            "Phase 3 — Categories",
            "Product taxonomy (simple CRUD, teaches patterns reused later).",
            [
                ("3.1", "Category model (name, slug, parent_id for nesting)", ""),
                ("3.2", "Repository + Service + API layers", ""),
                ("3.3", "Admin/staff create/update; public read", ""),
                ("3.4", "Alembic migration", ""),
            ],
            "GET/POST/PATCH/DELETE /api/v1/categories",
        ),
        (
            "Phase 4 — Products",
            "Catalog with pagination, filtering, validation.",
            [
                ("4.1", "Product model: name, slug, description, price, SKU, category_id, is_active", ""),
                ("4.2", "List with pagination (skip, limit) and filters (category, price range)", ""),
                ("4.3", "Admin/staff CRUD; public read for active products", ""),
                ("4.4", "Redis cache for product detail (product:{id}, TTL)", "Cache-aside pattern"),
                ("4.5", "Cache invalidation on update/delete", ""),
            ],
            "Full product catalog API with caching.",
        ),
        (
            "Phase 5 — Inventory Management",
            "Stock tracking separate from product catalog.",
            [
                ("5.1", "Inventory model: product_id, quantity, reserved_quantity", ""),
                ("5.2", "available = quantity - reserved_quantity", ""),
                ("5.3", "Reserve stock (cart/checkout), release (cart remove/cancel), deduct (order paid)", ""),
                ("5.4", "Low-stock alerts via background task (logged or email stub)", ""),
                ("5.5", "Admin endpoints: adjust stock, view inventory", ""),
            ],
            "Inventory never goes negative; reservations are transactional.",
        ),
        (
            "Phase 6 — Shopping Cart",
            "Per-user cart with inventory checks.",
            [
                ("6.1", "Cart + CartItem models (user_id, product_id, quantity)", ""),
                ("6.2", "Add/update/remove items", ""),
                ("6.3", "Validate product exists, is active, stock available", ""),
                ("6.4", "Reserve inventory on add; release on remove", ""),
                ("6.5", "GET /api/v1/cart with line totals", ""),
            ],
            "Authenticated cart with real-time stock validation.",
        ),
        (
            "Phase 7 — Coupon / Discount System",
            "Promotions applied at checkout.",
            [
                ("7.1", "Coupon model: code, type (percentage/fixed), value, min_order, max_uses, expires_at", ""),
                ("7.2", "Admin CRUD for coupons", ""),
                ("7.3", "POST /api/v1/coupons/validate — check eligibility", ""),
                ("7.4", "Apply coupon during order creation; track usage_count", ""),
            ],
            "Discounts applied correctly to order totals.",
        ),
        (
            "Phase 8 — Orders",
            "Checkout flow from cart to order.",
            [
                ("8.1", "Order + OrderItem models with status enum", ""),
                ("8.2", "Status flow: pending → paid → processing → shipped → delivered (or cancelled)", ""),
                ("8.3", "Create order from cart (snapshot prices, apply coupon)", ""),
                ("8.4", "Idempotency key header for duplicate prevention", ""),
                ("8.5", "Staff/admin: update status; customer: view own orders", ""),
                ("8.6", "Background task: order confirmation (mock email log)", ""),
            ],
            "Full checkout pipeline with transactional integrity.",
        ),
        (
            "Phase 9 — Payments (Mocked)",
            "Payment abstraction ready for a real provider later.",
            [
                ("9.1", "Payment model: order_id, amount, status, provider, transaction_id", ""),
                ("9.2", "PaymentService interface + MockPaymentProvider", ""),
                ("9.3", "POST /api/v1/payments — simulate success/failure", ""),
                ("9.4", "Webhook stub POST /api/v1/payments/webhook", ""),
                ("9.5", "On success: mark order paid, deduct inventory, clear cart", ""),
            ],
            "End-to-end purchase flow without a real payment gateway.",
        ),
        (
            "Phase 10 — Product Search",
            "Fast, filterable search.",
            [
                ("10.1", "PostgreSQL full-text search (tsvector on name + description)", ""),
                ("10.2", "GET /api/v1/search?q=...&category=...&min_price=...", ""),
                ("10.3", "Redis cache for popular search queries", ""),
                ("10.4", "Alembic migration for search index", ""),
            ],
            "Search with filters and caching.",
        ),
        (
            "Phase 11 — Testing",
            "Confidence for refactors and CI.",
            [],
            "uv run pytest with solid coverage of critical paths.",
        ),
        (
            "Phase 12 — DevOps & Deployment",
            "Production-ready packaging and automation.",
            [],
            "docker compose up locally; CI green; K8s manifests ready to apply.",
        ),
        (
            "Phase 13 — Documentation",
            "Complete setup, API, and deployment guides.",
            [],
            "README.md, docs/SETUP.md, docs/API.md, docs/DEPLOYMENT.md",
        ),
    ]

    for phase_title, goal, steps, deliverable in phases:
        add_heading(doc, phase_title, 2)
        add_paragraph(doc, f"Goal: {goal}", bold=True)
        if steps:
            add_table(
                doc,
                ["Step", "What We Do", "What You Learn"],
                [[s[0], s[1], s[2]] for s in steps],
            )
        add_paragraph(doc, f"Deliverable: {deliverable}", italic=True)
        doc.add_paragraph()

    # RBAC Roles table
    add_heading(doc, "RBAC Roles", 2)
    add_table(
        doc,
        ["Role", "Permissions"],
        [
            ["customer", "Own cart, orders, profile"],
            ["staff", "Manage products, inventory, orders"],
            ["admin", "Full access including users, coupons"],
        ],
    )

    # Order statuses
    add_heading(doc, "Order Status Flow", 2)
    add_code_block(doc, "pending → paid → processing → shipped → delivered\n    ↓\ncancelled (only if pending/unpaid)")
    doc.add_paragraph()

    # Testing structure
    add_heading(doc, "Testing Strategy", 2)
    add_table(
        doc,
        ["Layer", "What We Test"],
        [
            ["Unit", "Services (mock repos), coupon math, inventory logic, JWT utils"],
            ["Integration", "API endpoints with test DB (pytest + httpx.AsyncClient)"],
            ["Fixtures", "conftest.py: test DB, seeded users/products, auth headers"],
        ],
    )
    add_paragraph(doc, "Test structure:", bold=True)
    test_structure = """tests/
├── unit/
│   ├── test_inventory_service.py
│   ├── test_coupon_service.py
│   └── test_security.py
├── integration/
│   ├── test_auth.py
│   ├── test_products.py
│   ├── test_cart.py
│   ├── test_orders.py
│   └── test_search.py
└── conftest.py"""
    add_code_block(doc, test_structure)

    # DevOps details
    add_heading(doc, "DevOps & Deployment Details", 2)

    add_heading(doc, "Docker", 3)
    add_bullets(
        doc,
        [
            "Multi-stage Dockerfile (builder + slim runtime)",
            "docker-compose.yml: api, postgres, redis",
            "Health checks, non-root user, env via .env",
        ],
    )

    add_heading(doc, "GitHub Actions — CI (ci.yml)", 3)
    add_bullets(
        doc,
        [
            "Trigger: push and pull_request",
            "uv sync",
            "ruff lint (optional)",
            "pytest with coverage",
            "Build Docker image (smoke test)",
        ],
    )

    add_heading(doc, "GitHub Actions — CD (cd.yml)", 3)
    add_bullets(
        doc,
        [
            "Trigger: push to main",
            "Build and push image to GHCR",
            "Apply K8s manifests (or Helm upgrade)",
        ],
    )

    add_heading(doc, "Kubernetes Manifests", 3)
    k8s_structure = """k8s/
├── namespace.yaml
├── configmap.yaml
├── secret.yaml          # template only; real secrets external
├── deployment.yaml      # api replicas, probes, resources
├── service.yaml
├── ingress.yaml
├── postgres-statefulset.yaml  # or external managed DB
└── redis-deployment.yaml"""
    add_code_block(doc, k8s_structure)
    add_paragraph(doc, "Production practices:", bold=True)
    add_bullets(
        doc,
        [
            "Liveness/readiness probes on /health",
            "Resource limits",
            "Secrets via K8s Secrets / external vault",
            "DATABASE_URL and REDIS_URL from env",
            "Horizontal scaling (stateless API)",
        ],
    )

    # Documentation
    add_heading(doc, "Documentation Deliverables", 2)
    add_table(
        doc,
        ["Document", "Contents"],
        [
            ["README.md", "Overview, quick start, architecture diagram"],
            ["docs/SETUP.md", "uv, Docker, migrations, seed data"],
            ["docs/API.md", "Endpoint guide (supplements auto OpenAPI)"],
            ["docs/DEPLOYMENT.md", "Docker, K8s, env vars, production checklist"],
        ],
    )
    add_paragraph(
        doc,
        "OpenAPI is auto-generated at /docs and /redoc. Descriptions, examples, and tags will be added per module.",
    )
    doc.add_paragraph()

    # API Versioning
    add_heading(doc, "API Versioning Strategy", 1)
    add_bullets(
        doc,
        [
            "All routes under /api/v1/",
            "Breaking changes → /api/v2/ (v1 kept during migration)",
            "Version in URL (simple and explicit for teaching)",
        ],
    )

    # Design Decisions
    add_heading(doc, "Key Design Decisions", 1)
    add_table(
        doc,
        ["Decision", "Choice", "Rationale"],
        [
            ["Async vs sync SQLAlchemy", "Async (asyncpg)", "Fits FastAPI; scalable I/O"],
            ["Auth", "JWT access token (+ optional refresh)", "Stateless, standard for APIs"],
            ["Password hashing", "bcrypt via passlib", "Widely used, easy to teach"],
            ["Cache", "Redis cache-aside", "Product detail, search results"],
            ["Background tasks", "FastAPI BackgroundTasks first", "Simpler for tutorial; Celery optional later"],
            ["Payments", "Mock provider behind interface", "Swap for Stripe/PayPal later"],
            ["Search", "PostgreSQL FTS first", "No extra service; good for learning"],
            ["ID type", "UUID", "Safe for distributed systems"],
            ["Money", "Decimal / Numeric(10,2)", "Avoid float rounding bugs"],
        ],
    )

    # Teaching sessions
    add_heading(doc, "Suggested Teaching Order (Tutorial Sessions)", 1)
    add_table(
        doc,
        ["Session", "Topics", "Duration"],
        [
            ["1", "Phase 0–1: Bootstrap, Docker, DB", "2–3 hrs"],
            ["2", "Phase 2: Auth & RBAC", "2–3 hrs"],
            ["3", "Phase 3–4: Categories & Products + Redis", "2–3 hrs"],
            ["4", "Phase 5–6: Inventory & Cart", "2–3 hrs"],
            ["5", "Phase 7–9: Coupons, Orders, Payments", "3–4 hrs"],
            ["6", "Phase 10: Search", "1–2 hrs"],
            ["7", "Phase 11: Testing", "2–3 hrs"],
            ["8", "Phase 12–13: DevOps & Docs", "2–3 hrs"],
        ],
    )

    # End-to-end flow
    add_heading(doc, "End-to-End Purchase Flow", 1)
    add_numbered(
        doc,
        [
            "Customer registers and logs in → receives JWT token",
            "Customer browses products (cached via Redis)",
            "Customer adds items to cart → inventory reserved",
            "Customer applies coupon → eligibility validated",
            "Customer creates order → cart snapshot converted to order",
            "Customer pays (mock) → payment processed",
            "On success: order marked paid, stock deducted, cart cleared",
            "Background task logs order confirmation",
        ],
    )

    # Decisions needed
    add_heading(doc, "Decisions Needed Before Implementation", 1)
    add_numbered(
        doc,
        [
            "Async SQLAlchemy — OK, or prefer sync for simplicity?",
            "Refresh tokens — include in v1, or access-only first?",
            "Kubernetes — plain manifests or Helm chart?",
            "CI/CD target — GHCR + generic K8s, or a specific cloud (AWS EKS, GKE, etc.)?",
            "Search — PostgreSQL FTS only, or add Elasticsearch later as an optional module?",
        ],
    )

    # Next step
    add_heading(doc, "Next Step", 1)
    add_paragraph(
        doc,
        "Once this plan is confirmed (or adjusted), implementation begins with Phase 0: "
        "uv init, project skeleton, health check, and Docker Compose for Postgres + Redis.",
    )

    # Footer
    doc.add_paragraph()
    footer = doc.add_paragraph("E-Commerce Backend API — Build Plan Document")
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer.runs[0].italic = True
    footer.runs[0].font.size = Pt(10)
    footer.runs[0].font.color.rgb = RGBColor(100, 100, 100)

    return doc


if __name__ == "__main__":
    output_path = "docs/E-Commerce-Backend-API-Build-Plan.docx"
    document = build_document()
    document.save(output_path)
    print(f"Created: {output_path}")
