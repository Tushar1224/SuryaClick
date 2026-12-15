from fastapi import APIRouter, HTTPException
from fastapi.testclient import TestClient

from app.core.settings import Settings
from app.main import create_app


def create_test_app() -> TestClient:
    settings = Settings(
        _env_file=None,
        api_v1_prefix="/api/v1",
        cors_origins="http://localhost:3000, http://127.0.0.1:3000",
    )
    return TestClient(create_app(settings))


def test_health_returns_service_status() -> None:
    client = create_test_app()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "SuryaClick API",
        "version": "0.1.0",
    }


def test_api_is_mounted_under_v1_prefix() -> None:
    client = create_test_app()

    response = client.get("/api/v1/")

    assert response.status_code == 200
    assert response.json() == {"version": "v1"}


def test_validation_errors_use_structured_response() -> None:
    client = create_test_app()
    test_router = APIRouter()

    @test_router.get("/validation")
    def validate_count(count: int) -> dict[str, int]:
        return {"count": count}

    client.app.include_router(test_router, prefix="/api/v1/test")

    response = client.get("/api/v1/test/validation", params={"count": "invalid"})

    assert response.status_code == 422
    assert response.json() == {
        "error": {
            "code": "validation_error",
            "message": "Request validation failed",
            "details": [
                {
                    "location": ["query", "count"],
                    "message": "Input should be a valid integer, unable to parse string as an integer",
                    "type": "int_parsing",
                }
            ],
        }
    }


def test_http_errors_use_structured_response() -> None:
    client = create_test_app()
    test_router = APIRouter()

    @test_router.get("/failure")
    def fail() -> None:
        raise HTTPException(status_code=409, detail="Conflict")

    client.app.include_router(test_router, prefix="/api/v1/test")

    response = client.get("/api/v1/test/failure")

    assert response.status_code == 409
    assert response.json() == {"error": {"code": "http_error", "message": "Conflict"}}


def test_unhandled_errors_hide_internal_details() -> None:
    client = TestClient(
        create_app(Settings(_env_file=None)), raise_server_exceptions=False
    )
    test_router = APIRouter()

    @test_router.get("/failure")
    def fail() -> None:
        raise RuntimeError("internal detail")

    client.app.include_router(test_router, prefix="/api/v1/test")

    response = client.get("/api/v1/test/failure")

    assert response.status_code == 500
    assert response.json() == {
        "error": {
            "code": "internal_server_error",
            "message": "An unexpected error occurred",
        }
    }


def test_cors_origins_are_parsed_from_configuration() -> None:
    settings = Settings(
        _env_file=None, cors_origins="https://a.example, https://b.example"
    )

    assert settings.cors_origin_list == ["https://a.example", "https://b.example"]


def test_settings_load_values_from_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_NAME", "Test API")
    monkeypatch.setenv("API_V1_PREFIX", "/api/custom")
    monkeypatch.setenv("CORS_ORIGINS", "https://app.example")

    settings = Settings(_env_file=None)

    assert settings.app_name == "Test API"
    assert settings.api_v1_prefix == "/api/custom"
    assert settings.cors_origin_list == ["https://app.example"]
