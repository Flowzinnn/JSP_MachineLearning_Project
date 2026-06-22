from pathlib import Path

import joblib


def load_model(model_path: Path):
    model_path = Path(model_path)
    if not model_path.exists():
        return None
    return joblib.load(model_path)


def save_model(model, model_path: Path) -> Path:
    model_path = Path(model_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    return model_path
