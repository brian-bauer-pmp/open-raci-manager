import uuid

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.errors import ApiError
from app.api.routes_admin import router as admin_router
from app.api.routes_health import router as health_router
from app.api.routes_me import router as me_router
from app.api.routes_raci import router as raci_router
from app.config import settings
from app.services.publish import PublishError

PROBLEM_JSON = "application/problem+json"


def _problem(request: Request, status: int, title: str,
             detail: str) -> JSONResponse:
    """RFC 9457 problem+json per API_CONTRACTS error model, with
    request_id correlation."""
    return JSONResponse(
        status_code=status,
        media_type=PROBLEM_JSON,
        content={"type": "about:blank", "title": title,
                 "status": status, "detail": detail,
                 "request_id": getattr(request.state,
                                       "request_id", None)})


def create_app() -> FastAPI:
    settings.validate_auth_config()  # fail closed on bad auth env
    app = FastAPI(title=settings.app_name, version="0.1.0")

    @app.middleware("http")
    async def request_id_middleware(request: Request, call_next):
        request.state.request_id = uuid.uuid4().hex
        response = await call_next(request)
        response.headers["X-Request-Id"] = request.state.request_id
        return response

    @app.exception_handler(StarletteHTTPException)
    async def http_exc_handler(request: Request, exc):
        return _problem(request, exc.status_code,
                        "Request failed", str(exc.detail))

    @app.exception_handler(RequestValidationError)
    async def validation_exc_handler(request: Request, exc):
        return _problem(request, 422, "Validation failed",
                        "; ".join(
                            f"{'.'.join(map(str, e['loc']))}: "
                            f"{e['msg']}" for e in exc.errors()))

    @app.exception_handler(PublishError)
    async def publish_exc_handler(request: Request, exc: PublishError):
        return _problem(request, exc.status_code, "Publish failed",
                        exc.detail)

    @app.exception_handler(ApiError)
    async def api_exc_handler(request: Request, exc: ApiError):
        return _problem(request, exc.status_code, "Request failed",
                        exc.detail)

    app.include_router(health_router)
    app.include_router(raci_router)
    app.include_router(admin_router)
    app.include_router(me_router)
    return app


app = create_app()
