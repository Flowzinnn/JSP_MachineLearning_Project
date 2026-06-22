from collections.abc import Mapping

import pandas as pd

FEATURE_COLUMNS = [
    "job_title",
    "experience_years",
    "education_level",
    "skills_count",
    "industry",
    "company_size",
    "location",
    "remote_work",
    "certifications",
]


def normalize_payload(payload: Mapping[str, object]) -> dict[str, object]:
    normalized = dict(payload)

    for column in FEATURE_COLUMNS:
        normalized.setdefault(column, None)

    return normalized


def build_feature_frame(payload: Mapping[str, object]) -> pd.DataFrame:
    normalized_payload = normalize_payload(payload)
    return pd.DataFrame([[normalized_payload[column] for column in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)
