from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from app.api.routes.health import router as health_router
from app.api.routes.prediction import router as prediction_router
from app.core.config import get_settings
from app.core.paths import FRONTEND_DIR, ensure_project_directories

FRONTEND_ASSETS = {
    "/": ("index.html", "text/html"),
    "/index.html": ("index.html", "text/html"),
    "/app.js": ("app.js", "text/javascript"),
    "/styles.css": ("styles.css", "text/css"),
}


def create_app() -> FastAPI:
    settings = get_settings()
    ensure_project_directories()

    app = FastAPI(title=settings.project_name, version="0.1.0")

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins_list,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health_router, prefix=settings.api_v1_prefix)
    app.include_router(prediction_router, prefix=settings.api_v1_prefix)

    for route_path, (filename, media_type) in FRONTEND_ASSETS.items():
        app.add_api_route(
            route_path,
            lambda filename=filename, media_type=media_type: FileResponse(
                FRONTEND_DIR / filename, media_type=media_type
            ),
            methods=["GET"],
            include_in_schema=False,
        )

    return app


app = create_app()
