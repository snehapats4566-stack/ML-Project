"""Text preprocessing and validation helpers for ReviewIQ."""

import re
from typing import Tuple


def clean_review_text(text: str) -> str:
    """Normalize review text to match the training preprocessing pipeline.

    Steps:
    1. Convert to lowercase.
    2. Remove non-alphabetic characters and punctuation.
    3. Collapse repeated whitespace and trim edges.
    """
    if not isinstance(text, str):
        text = str(text) if text is not None else ""
    lowercased = text.lower()
    letters_only = re.sub(r"[^a-zA-Z\s]", " ", lowercased)
    normalized = re.sub(r"\s+", " ", letters_only).strip()
    return normalized


def validate_review_input(raw_text: str) -> Tuple[bool, str, str]:
    """Validate user-submitted review text before inference.

    Returns:
        (is_valid, cleaned_text, error_message)
    """
    if raw_text is None or not str(raw_text).strip():
        return False, "", "Please enter a product review before clicking Analyze Review."

    cleaned = clean_review_text(raw_text)
    if not cleaned:
        return (
            False,
            "",
            "Your input contains no alphabetic words after removing special characters. "
            "Please include descriptive words (e.g., 'Great quality and fast shipping').",
        )

    if len(cleaned) < 3:
        return (
            False,
            "",
            "Please enter a slightly longer review (at least 3 characters) for meaningful analysis.",
        )

    return True, cleaned, ""
