import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.v1.router import router as api_v1_router
from app.core.errors import ErrorResponse
from app.core.logging import configure_logging
from app.core.settings import Settings, get_settings
from app.schemas.health import HealthResponse

logger = logging.getLogger(__name__)


def create_app(settings: Settings | None = None) -> FastAPI:
    app_settings = settings or get_settings()
    configure_logging(app_settings.log_level)

    application = FastAPI(
        title=app_settings.app_name,
        version=app_settings.app_version,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=app_settings.cors_origin_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    application.include_router(api_v1_router, prefix=app_settings.api_v1_prefix)

    @application.get("/health", response_model=HealthResponse, tags=["health"])
    def health_check() -> HealthResponse:
        return HealthResponse(
            status="ok",
            service=app_settings.app_name,
            version=app_settings.app_version,
        )

    @application.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request,
        exc: StarletteHTTPException,
    ) -> JSONResponse:
        message = exc.detail if isinstance(exc.detail, str) else "Request failed"
        logger.warning(
            "HTTP request failed",
            extra={
                "path": request.url.path,
                "status_code": exc.status_code,
                "error_code": "http_error",
            },
        )
        body = ErrorResponse(error={"code": "http_error", "message": message})
        return JSONResponse(
            status_code=exc.status_code,
            content=body.model_dump(exclude_none=True),
            headers=exc.headers,
        )

    @application.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        details = [
            {
                "location": list(error["loc"]),
                "message": error["msg"],
                "type": error["type"],
            }
            for error in exc.errors()
        ]
        logger.info(
            "Request validation failed",
            extra={
                "path": request.url.path,
                "status_code": 422,
                "error_code": "validation_error",
            },
        )
        body = ErrorResponse(
            error={
                "code": "validation_error",
                "message": "Request validation failed",
                "details": details,
            }
        )
        return JSONResponse(
            status_code=422,
            content=body.model_dump(exclude_none=True),
        )

    @application.exception_handler(Exception)
    async def unhandled_exception_handler(
        request: Request,
        exc: Exception,
    ) -> JSONResponse:
        logger.error(
            "Unhandled server error",
            exc_info=(type(exc), exc, exc.__traceback__),
            extra={
                "path": request.url.path,
                "status_code": 500,
                "error_code": "internal_server_error",
            },
        )
        body = ErrorResponse(
            error={
                "code": "internal_server_error",
                "message": "An unexpected error occurred",
            }
        )
        return JSONResponse(
            status_code=500,
            content=body.model_dump(exclude_none=True),
        )

    return application


app = create_app()
