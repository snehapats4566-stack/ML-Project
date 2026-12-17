"""Machine Learning model loading, inference, and evaluation utilities."""

from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
)
from sklearn.model_selection import train_test_split

from utils.preprocessing import clean_review_text

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "review_model.pkl"
VECTORIZER_PATH = BASE_DIR / "tfidf_vectorizer.pkl"

CATEGORY_META: Dict[str, Dict[str, str]] = {
    "HIGH": {
        "sentiment": "Positive",
        "headline": "Positive Customer Experience",
        "description": "The review expresses strong satisfaction, praise, or willingness to recommend the product.",
        "badge_bg": "#14532D",
        "badge_text": "#A7F3D0",
        "card_bg": "linear-gradient(145deg, #0E2218 0%, #13171A 100%)",
        "border": "#1F7A4C",
        "accent": "#4ADE80",
    },
    "MEDIUM": {
        "sentiment": "Neutral",
        "headline": "Neutral / Mixed Feedback",
        "description": "The review indicates acceptable performance or moderate satisfaction with room for improvement.",
        "badge_bg": "#272C33",
        "badge_text": "#E2E8F0",
        "card_bg": "linear-gradient(145deg, #191D22 0%, #131619 100%)",
        "border": "#3E4650",
        "accent": "#CBD5E1",
    },
    "LOW": {
        "sentiment": "Negative",
        "headline": "Negative Customer Experience",
        "description": "The review reflects dissatisfaction, product defects, or disappointment with value or delivery.",
        "badge_bg": "#7F1D1D",
        "badge_text": "#FECACA",
        "card_bg": "linear-gradient(145deg, #271215 0%, #141619 100%)",
        "border": "#B91C1C",
        "accent": "#F87171",
    },
}


@dataclass
class PredictionResult:
    """Structured output returned by the ReviewIQ ML pipeline."""

    raw_review: str
    cleaned_review: str
    category: str
    sentiment_label: str
    probabilities: Dict[str, float]
    top_probability: float
    matched_tokens: List[str]
    total_tokens: int


def load_ml_artifacts(
    model_path: Path = MODEL_PATH,
    vectorizer_path: Path = VECTORIZER_PATH,
) -> Tuple[Optional[object], Optional[object], Optional[str]]:
    """Load the saved MultinomialNB model and TF-IDF vectorizer safely."""
    if not model_path.exists():
        return None, None, f"Saved model file not found at: {model_path}"
    if not vectorizer_path.exists():
        return None, None, f"Saved TF-IDF vectorizer file not found at: {vectorizer_path}"

    try:
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        return model, vectorizer, None
    except Exception as exc:
        return None, None, f"Failed to load ML artifacts: {exc}"


def predict_review(raw_review: str, model: object, vectorizer: object) -> PredictionResult:
    """Run the full inference pipeline: preprocess -> TF-IDF -> Naive Bayes."""
    cleaned = clean_review_text(raw_review)
    features = vectorizer.transform([cleaned])
    predicted_category = str(model.predict(features)[0])

    # Extract actual model class probabilities from MultinomialNB
    raw_probs = model.predict_proba(features)[0]
    classes = [str(c) for c in model.classes_]
    probabilities = {cls: float(prob) for cls, prob in zip(classes, raw_probs)}
    top_probability = float(probabilities.get(predicted_category, max(raw_probs)))

    # Inspect which tokens in the user's review exist in the saved TF-IDF vocabulary
    vocab = getattr(vectorizer, "vocabulary_", {})
    tokens = cleaned.split()
    matched_tokens = []
    seen = set()
    for tok in tokens:
        if tok in vocab and tok not in seen:
            matched_tokens.append(tok)
            seen.add(tok)

    meta = CATEGORY_META.get(predicted_category, {})
    sentiment_label = meta.get("sentiment", predicted_category)

    return PredictionResult(
        raw_review=raw_review.strip(),
        cleaned_review=cleaned,
        category=predicted_category,
        sentiment_label=sentiment_label,
        probabilities=probabilities,
        top_probability=top_probability,
        matched_tokens=matched_tokens,
        total_tokens=len(tokens),
    )


def evaluate_saved_model(
    df: pd.DataFrame,
    model: object,
    vectorizer: object,
    test_size: float = 0.2,
    random_state: int = 42,
) -> Dict[str, object]:
    """Evaluate the saved model on a stratified 80:20 split of the dataset."""
    text_col = "cleaned_review" if "cleaned_review" in df.columns else "review"
    texts = df[text_col].astype(str).apply(clean_review_text)
    labels = df["category"].astype(str)

    _, X_test, _, y_test = train_test_split(
        texts,
        labels,
        test_size=test_size,
        random_state=random_state,
        stratify=labels,
    )

    X_test_vec = vectorizer.transform(X_test)
    y_pred = model.predict(X_test_vec)

    ordered_labels = ["HIGH", "MEDIUM", "LOW"]
    cm = confusion_matrix(y_test, y_pred, labels=ordered_labels)
    report_dict = classification_report(
        y_test,
        y_pred,
        labels=ordered_labels,
        output_dict=True,
        zero_division=0,
    )

    return {
        "test_samples": len(y_test),
        "accuracy": float(accuracy_score(y_test, y_pred)),
        "precision_weighted": float(precision_score(y_test, y_pred, average="weighted", zero_division=0)),
        "recall_weighted": float(recall_score(y_test, y_pred, average="weighted", zero_division=0)),
        "f1_weighted": float(f1_score(y_test, y_pred, average="weighted", zero_division=0)),
        "labels": ordered_labels,
        "confusion_matrix": cm,
        "classification_report": report_dict,
    }


def get_model_metadata(model: object, vectorizer: object) -> Dict[str, object]:
    """Return real metadata inspected from the loaded model and vectorizer."""
    vocab = getattr(vectorizer, "vocabulary_", {})
    return {
        "model_type": type(model).__name__,
        "vectorizer_type": type(vectorizer).__name__,
        "vocabulary_size": len(vocab),
        "classes": [str(c) for c in getattr(model, "classes_", [])],
        "ngram_range": getattr(vectorizer, "ngram_range", (1, 1)),
        "alpha": getattr(model, "alpha", None),
    }
