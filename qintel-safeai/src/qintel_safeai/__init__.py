"""Heuristic safety checks for prompts and text."""

from dataclasses import dataclass

from qcore.detector import (
    detect_jailbreak,
    detect_prompt_injection,
    detect_secret,
)
from qcore.scoring import risk_score


@dataclass(frozen=True)
class SafetyResult:
    allowed: bool
    risk_score: int
    categories: tuple[str, ...]


def check_safety(text: str) -> SafetyResult:
    """Block text matching any built-in heuristic safety indicator."""
    categories = tuple(
        category
        for category, detector in (
            ("prompt_injection", detect_prompt_injection),
            ("jailbreak", detect_jailbreak),
            ("secret", detect_secret),
        )
        if detector(text)
    )
    return SafetyResult(
        allowed=not categories,
        risk_score=risk_score(text),
        categories=categories,
    )


__all__ = [
    "SafetyResult",
    "check_safety",
    "detect_jailbreak",
    "detect_prompt_injection",
    "detect_secret",
    "risk_score",
]
