from pathlib import Path
import argparse
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from app.core.paths import MODELS_DIR, RAW_DATA_DIR
from app.ml.training import train_model


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train the salary prediction model.")
    parser.add_argument(
        "--dataset",
        type=Path,
        default=RAW_DATA_DIR / "job_salary_dataset.csv",
        help="Path to the raw dataset CSV file.",
    )
    parser.add_argument(
        "--target",
        type=str,
        default="salary",
        help="Name of the target column.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=MODELS_DIR / "salary_model.joblib",
        help="Path where the trained model will be saved.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    result = train_model(args.dataset, args.target, args.output)
    print(f"Best model: {result.model_name}")
    print(f"Model saved to: {result.model_path}")
    print(f"Baseline MAE: {result.baseline_mae:.4f}")
    print(f"MAE: {result.mae:.4f}")
    print(f"RMSE: {result.rmse:.4f}")
    print(f"R2: {result.r2:.4f}")
    print(f"Cross-validation R2: {result.cv_mean:.4f} (+/- {result.cv_std:.4f})")


if __name__ == "__main__":
    main()
