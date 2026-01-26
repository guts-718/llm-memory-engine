# decay maths

import time


def compute_decay_score(
    *,
    created_at: float,
    last_accessed: float,
    base_confidence: float,
    half_life_seconds: int
) -> float:
    """
    Exponential decay.
    """
    age = time.time() - last_accessed
    decay_factor = 0.5 ** (age / half_life_seconds)
    return round(base_confidence * decay_factor, 4)


def effective_confidence(confidence: float, decay_score: float) -> float:
    return confidence * decay_score
