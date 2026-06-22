from fastapi import APIRouter

from app.core.config import get_settings
from app.services.predictor import get_predictor

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check() -> dict[str, str | bool]:
    settings = get_settings()
    predictor = get_predictor(settings.model_path)
    return {
        "status": "ok",
        "model_ready": predictor.is_ready,
    }
