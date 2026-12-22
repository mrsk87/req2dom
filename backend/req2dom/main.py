from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from .api.routes import router
from .config import Settings
from .errors import Req2DomError
from .extraction.registry import ExtractorRegistry


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    app = FastAPI(title="req2dom API", description="Turns software requirements into domain models", version="2.0.0")
    app.state.settings = settings
    app.state.registry = ExtractorRegistry(settings)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_methods=["GET", "POST"],
        allow_headers=["Content-Type"],
    )
    app.add_exception_handler(Req2DomError, _handle_known_error)
    app.include_router(router)
    return app


def _handle_known_error(_request: Request, error: Exception) -> JSONResponse:
    status_code = error.status_code if isinstance(error, Req2DomError) else 500
    return JSONResponse(status_code=status_code, content={"detail": str(error)})


app = create_app()
