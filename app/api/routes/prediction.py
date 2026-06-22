from fastapi import APIRouter, HTTPException, status

from app.api.schemas.prediction import SalaryPredictionRequest, SalaryPredictionResponse
from app.core.config import get_settings
from app.services.predictor import get_predictor

router = APIRouter(prefix="/predictions", tags=["predictions"])


@router.post("/salary", response_model=SalaryPredictionResponse, status_code=status.HTTP_200_OK)
def predict_salary(payload: SalaryPredictionRequest) -> SalaryPredictionResponse:
    settings = get_settings()
    predictor = get_predictor(settings.model_path)

    try:
        estimated_salary = predictor.predict(payload)
    except FileNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)) from exc
    except ValueError as exc:
        raise HTTPException(status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)) from exc

    return SalaryPredictionResponse(
        estimated_salary=estimated_salary,
        currency="BRL",
        model_name=settings.model_name,
        message="Prediction completed successfully.",
    )
