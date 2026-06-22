from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

from app.core.paths import BASE_DIR, MODELS_DIR


class Settings(BaseSettings):
    project_name: str = "Salary Prediction API"
    api_v1_prefix: str = "/api/v1"
    model_name: str = "salary-regressor"
    model_path: Path = MODELS_DIR / "salary_model.joblib"
    cors_origins: str = "http://localhost:3000,http://localhost:5173"

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache

def get_settings() -> Settings:
    return Settings()
