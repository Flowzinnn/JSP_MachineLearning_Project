from functools import lru_cache
from pathlib import Path

from app.api.schemas.prediction import SalaryPredictionRequest
from app.ml.feature_schema import build_feature_frame
from app.ml.pipeline import load_model


class SalaryPredictor:
    def __init__(self, model_path: Path) -> None:
        self.model_path = Path(model_path)
        self._model = load_model(self.model_path)

    @property
    def is_ready(self) -> bool:
        return self._model is not None

    def predict(self, payload: SalaryPredictionRequest) -> float:
        if self._model is None:
            raise FileNotFoundError(
                f"Model file not found at '{self.model_path}'. Train the model first and save it there."
            )

        feature_frame = build_feature_frame(payload.model_dump())
        prediction = self._model.predict(feature_frame)

        if len(prediction) == 0:
            raise ValueError("The model returned an empty prediction result.")

        return float(prediction[0])


@lru_cache
def get_predictor(model_path: Path) -> SalaryPredictor:
    return SalaryPredictor(model_path)
