"""Unit tests for custom exception handling."""

import pytest
from httpx import AsyncClient

from app.core.exceptions import AppException, NotFoundError


@pytest.mark.asyncio
async def test_not_found_error_handler(client: AsyncClient, app) -> None:
    @app.get("/api/v1/test-not-found")
    async def trigger_not_found() -> None:
        raise NotFoundError("Product not found")

    response = await client.get("/api/v1/test-not-found")

    assert response.status_code == 404
    data = response.json()
    assert data["error"]["code"] == "not_found"
    assert data["error"]["message"] == "Product not found"


@pytest.mark.asyncio
async def test_app_exception_with_details(client: AsyncClient, app) -> None:
    @app.get("/api/v1/test-app-error")
    async def trigger_app_error() -> None:
        raise AppException(
            "Invalid input",
            status_code=400,
            error_code="invalid_input",
            details={"field": "email"},
        )

    response = await client.get("/api/v1/test-app-error")

    assert response.status_code == 400
    data = response.json()
    assert data["error"]["code"] == "invalid_input"
    assert data["error"]["details"]["field"] == "email"
