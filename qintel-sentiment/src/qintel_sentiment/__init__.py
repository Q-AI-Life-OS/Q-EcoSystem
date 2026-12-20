"""Lexicon-based sentiment, emotion, mood, and trend analysis."""

from qintel_sentiment.analysis import (
    SentimentResult,
    analyze_sentiment,
    analyze_trends,
    classify_emotions,
    detect_mood,
)

__all__ = [
    "SentimentResult",
    "analyze_sentiment",
    "analyze_trends",
    "classify_emotions",
    "detect_mood",
]
