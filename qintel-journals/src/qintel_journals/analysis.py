from __future__ import annotations

from collections import Counter
import re
from typing import Iterable, Optional

from qintel_journals.models import JournalEntry, MoodEntry


STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "but", "by", "for", "from",
    "had", "has", "have", "he", "her", "hers", "him", "his", "i", "in",
    "is", "it", "its", "me", "of", "on", "or", "our", "she", "so", "that",
    "the", "their", "them", "then", "there", "they", "this", "to", "was",
    "we", "were", "with", "you", "your",
}


def extract_themes(text: str, limit: int = 5) -> list[str]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer")

    words = re.findall(r"[A-Za-z][A-Za-z'-]{2,}", text.lower())
    themes = Counter(word for word in words if word not in STOP_WORDS)
    return [theme for theme, _ in themes.most_common(limit)]


def track_mood(entries: Iterable[MoodEntry]) -> dict[str, object]:
    moods = list(entries)
    if not moods:
        return {
            "count": 0,
            "average": None,
            "latest": None,
            "minimum": None,
            "maximum": None,
        }
    if not all(isinstance(entry, MoodEntry) for entry in moods):
        raise TypeError("entries must contain MoodEntry instances")

    scores = [float(entry.score) for entry in moods]
    dated = [entry for entry in moods if entry.recorded_at is not None]
    dated.sort(key=lambda entry: entry.recorded_at)
    latest = dated[-1].score if dated else moods[-1].score

    return {
        "count": len(scores),
        "average": round(sum(scores) / len(scores), 2),
        "latest": latest,
        "minimum": min(scores),
        "maximum": max(scores),
    }


def analyze_trends(entries: Iterable[JournalEntry]) -> dict[str, object]:
    journals = list(entries)
    if not all(isinstance(entry, JournalEntry) for entry in journals):
        raise TypeError("entries must contain JournalEntry instances")

    dated = [
        entry for entry in journals
        if entry.created_at is not None and entry.mood is not None
    ]
    dated.sort(key=lambda entry: entry.created_at)
    moods = [float(entry.mood) for entry in dated]

    if len(moods) < 2:
        return {
            "trend": "insufficient_data",
            "average": round(sum(moods) / len(moods), 2) if moods else None,
            "change": None,
            "count": len(moods),
        }

    midpoint = max(1, len(moods) // 2)
    earlier = sum(moods[:midpoint]) / midpoint
    later = sum(moods[midpoint:]) / (len(moods) - midpoint)
    change = later - earlier

    if change > 0.25:
        trend = "improving"
    elif change < -0.25:
        trend = "declining"
    else:
        trend = "stable"

    return {
        "trend": trend,
        "average": round(sum(moods) / len(moods), 2),
        "change": round(change, 2),
        "count": len(moods),
    }


def generate_reflection(text: str, themes: Optional[Iterable[str]] = None) -> str:
    if not isinstance(text, str) or not text.strip():
        raise ValueError("text must be a non-empty string")

    detected_themes = list(themes) if themes is not None else extract_themes(text, 3)
    if detected_themes:
        subjects = ", ".join(str(theme) for theme in detected_themes[:3])
        return f"You reflected on {subjects}. Consider what supported or challenged you, and choose one small step for the next day."
    return "You took a moment to reflect. Consider what you learned and choose one small step for the next day."
