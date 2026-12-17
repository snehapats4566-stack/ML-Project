"""Dataset loading and filtering helpers for ReviewIQ."""

from pathlib import Path
from typing import Dict, List, Optional, Tuple

import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "product_reviews.csv"

CATEGORY_TO_SENTIMENT = {
    "HIGH": "Positive",
    "MEDIUM": "Neutral",
    "LOW": "Negative",
}


def load_dataset(dataset_path: Path = DATASET_PATH) -> Tuple[Optional[pd.DataFrame], Optional[str]]:
    """Load product_reviews.csv safely with basic schema validation."""
    if not dataset_path.exists():
        return None, f"Dataset file not found at: {dataset_path}"

    try:
        df = pd.read_csv(dataset_path)
        required_cols = {"review", "rating", "category"}
        missing = required_cols - set(df.columns)
        if missing:
            return None, f"Dataset is missing required columns: {', '.join(sorted(missing))}"

        df = df.copy()
        df["sentiment"] = df["category"].astype(str).map(CATEGORY_TO_SENTIMENT).fillna("Unknown")
        return df, None
    except Exception as exc:
        return None, f"Failed to load dataset: {exc}"


def filter_dataset(
    df: pd.DataFrame,
    search_query: str = "",
    selected_categories: Optional[List[str]] = None,
    selected_ratings: Optional[List[int]] = None,
) -> pd.DataFrame:
    """Filter the dataset by text search, categories, and star ratings."""
    filtered = df.copy()

    if selected_categories:
        filtered = filtered[filtered["category"].isin(selected_categories)]

    if selected_ratings:
        filtered = filtered[filtered["rating"].isin(selected_ratings)]

    query = (search_query or "").strip().lower()
    if query:
        mask = filtered["review"].astype(str).str.lower().str.contains(query, regex=False)
        if "cleaned_review" in filtered.columns:
            mask = mask | filtered["cleaned_review"].astype(str).str.lower().str.contains(
                query, regex=False
            )
        filtered = filtered[mask]

    return filtered


def get_dataset_summary(df: pd.DataFrame) -> Dict[str, object]:
    """Compute real summary statistics from the loaded dataset."""
    return {
        "total_records": int(len(df)),
        "num_columns": int(len(df.columns)),
        "columns": list(df.columns),
        "unique_reviews": int(df["review"].nunique()),
        "missing_values": int(df.isnull().sum().sum()),
        "category_counts": df["category"].value_counts().to_dict(),
        "rating_counts": df["rating"].value_counts().sort_index().to_dict(),
    }
