from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.tree import DecisionTreeRegressor

from app.ml.pipeline import save_model

CANDIDATE_MODELS = {
    "Regressao Linear": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42, max_depth=10),
}


@dataclass
class TrainingResult:
    model_path: Path
    model_name: str
    baseline_mae: float
    mae: float
    rmse: float
    r2: float
    cv_mean: float
    cv_std: float


def _build_preprocessor(features: pd.DataFrame) -> ColumnTransformer:
    numeric_columns = features.select_dtypes(include=["number"]).columns.tolist()
    categorical_columns = features.select_dtypes(exclude=["number"]).columns.tolist()

    numeric_pipeline = Pipeline(steps=[("imputer", SimpleImputer(strategy="median"))])
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("encoder", OneHotEncoder(handle_unknown="ignore")),
        ]
    )

    return ColumnTransformer(
        transformers=[
            ("numeric", numeric_pipeline, numeric_columns),
            ("categorical", categorical_pipeline, categorical_columns),
        ]
    )


def train_model(dataset_path: Path, target_column: str, model_path: Path) -> TrainingResult:
    dataset_path = Path(dataset_path)
    model_path = Path(model_path)

    if not dataset_path.exists():
        raise FileNotFoundError(f"Dataset not found at '{dataset_path}'.")

    dataset = pd.read_csv(dataset_path)
    if target_column not in dataset.columns:
        raise ValueError(f"Target column '{target_column}' was not found in the dataset.")

    features = dataset.drop(columns=[target_column])
    target = dataset[target_column]

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.2,
        random_state=42,
    )

    baseline_prediction = np.full(shape=len(y_test), fill_value=y_train.mean())
    baseline_mae = mean_absolute_error(y_test, baseline_prediction)

    best_name = None
    best_pipeline = None
    best_mae = float("inf")

    for name, regressor in CANDIDATE_MODELS.items():
        pipeline = Pipeline(
            steps=[
                ("preprocessor", _build_preprocessor(features)),
                ("regressor", regressor),
            ]
        )
        pipeline.fit(x_train, y_train)
        predictions = pipeline.predict(x_test)
        mae = mean_absolute_error(y_test, predictions)

        if mae < best_mae:
            best_mae = mae
            best_name = name
            best_pipeline = pipeline

    predictions = best_pipeline.predict(x_test)
    mae = mean_absolute_error(y_test, predictions)
    rmse = float(np.sqrt(mean_squared_error(y_test, predictions)))
    r2 = r2_score(y_test, predictions)

    cv_scores = cross_val_score(best_pipeline, features, target, cv=5, scoring="r2")

    save_model(best_pipeline, model_path)

    return TrainingResult(
        model_path=model_path,
        model_name=best_name,
        baseline_mae=baseline_mae,
        mae=mae,
        rmse=rmse,
        r2=r2,
        cv_mean=cv_scores.mean(),
        cv_std=cv_scores.std(),
    )
