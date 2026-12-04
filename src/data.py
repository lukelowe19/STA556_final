from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/raw/processed.cleveland.data")
PROCESSED_PATH = Path("data/processed/cleveland_clean.csv")

COLUMNS = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
    "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num",
]


def load_raw(
    path: Path = RAW_PATH
) -> pd.DataFrame:
    """Read the raw Cleveland file; '?' is coded as missing."""
    return pd.read_csv(
        path,
        header=None,
        names=COLUMNS,
        na_values="?"
    )


def clean_cleveland(
    data: pd.DataFrame
) -> pd.DataFrame:
    """Return a cleaned copy: binary outcome and labelled categoricals."""
    cleaned = data.copy()

    cleaned["disease"] = (cleaned["num"] > 0).astype(int)
    cleaned["sex"] = cleaned["sex"].map({0: "female", 1: "male"})
    cleaned["exang"] = cleaned["exang"].map({0: "no", 1: "yes"})
    cleaned["cp"] = cleaned["cp"].map({
        1: "typical angina",
        2: "atypical angina",
        3: "non-anginal pain",
        4: "asymptomatic",
    })

    return cleaned


def summarize_missing(
    data: pd.DataFrame
) -> pd.DataFrame:
    """Return count and percent missing for columns with any missing values."""
    summary = pd.DataFrame({
        "n_missing": data.isna().sum(),
        "pct_missing": data.isna().mean() * 100,
    })

    return summary.loc[summary["n_missing"] > 0]


def select_complete_cases(
    data: pd.DataFrame,
    columns: list[str]
) -> pd.DataFrame:
    """Return rows with no missing values in the given columns."""
    return data.dropna(subset=columns)


def validate_data(
    data: pd.DataFrame
) -> None:
    """Raise ValueError if the cleaned data violate basic expectations."""
    needed = {"age", "thalach", "disease"}
    absent = needed - set(data.columns)
    if absent:
        raise ValueError(f"missing columns: {sorted(absent)}")

    if len(data) != 303:
        raise ValueError(f"expected 303 rows, found {len(data)}")

    if not set(data["disease"].unique()) <= {0, 1}:
        raise ValueError("disease must be coded 0/1")

    if data["thalach"].isna().any():
        raise ValueError("thalach contains missing values")

    if not data["thalach"].between(60, 220).all():
        raise ValueError("thalach outside plausible range (60-220 bpm)")


def save_processed(
    data: pd.DataFrame,
    path: Path = PROCESSED_PATH
) -> None:
    """Write analysis data to CSV (side effect kept at the boundary)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(path, index=False)