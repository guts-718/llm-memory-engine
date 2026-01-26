from typing import Optional


def detect_conflict(existing_value, new_value) -> bool:
    return existing_value != new_value


def resolve_conflict(
    *,
    old_confidence: float,
    new_confidence: float,
    confidence_threshold: float = 0.15
) -> str:
    """
    Returns:
    - "supersede_old"
    - "keep_old"
    - "require_human_review"
    """
    delta = new_confidence - old_confidence

    if abs(delta) < confidence_threshold:
        return "require_human_review"

    return "supersede_old" if delta > 0 else "keep_old"
