from dataclasses import dataclass
import re
from typing import Iterable


POSITIVE_WORDS = {
    "amazing", "best", "calm", "confident", "delighted", "enjoy", "excited",
    "excellent", "fantastic", "good", "grateful", "great", "happy", "hopeful",
    "joy", "joyful", "love", "loved", "nice", "peaceful", "positive", "proud",
    "relaxed", "wonderful",
}

NEGATIVE_WORDS = {
    "afraid", "angry", "anxious", "awful", "bad",     "disappointed", "hate",
    "hated", "hurt", "lonely", "negative", "sad", "scared", "stress", "stressed",
    "terrible", "unhappy", "upset", "worry", "worried",
}

EMOTION_WORDS = {
    "anger": {"angry", "furious", "hate", "hated", "irritated", "mad"},
    "fear": {"afraid", "anxious", "nervous", "scared", "worried"},
    "joy": {"delighted", "enjoy", "excited", "happy", "joy", "joyful"},
    "sadness": {"disappointed", "lonely", "sad", "unhappy", "upset"},
    "calm": {"calm", "peaceful", "relaxed"},
    "gratitude": {"grateful", "thankful"},
}

NEGATIONS = {"cannot", "don't", "isn't", "never", "no", "not", "wasn't", "won't"}
WORD_PATTERN = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?")


@dataclass(frozen=True)
class SentimentResult:
    label: str
    score: float
    positive_count: int
    negative_count: int


def analyze_sentiment(text: str) -> SentimentResult:
    words = _tokenize(text)
    values = []
    for index, word in enumerate(words):
        if word in POSITIVE_WORDS:
            values.append(-1 if _is_negated(words, index) else 1)
        elif word in NEGATIVE_WORDS:
            values.append(1 if _is_negated(words, index) else -1)

    positive_count = sum(value > 0 for value in values)
    negative_count = sum(value < 0 for value in values)
    score = sum(values) / len(values) if values else 0.0
    score = round(score, 2)

    if score >= 0.15:
        label = "positive"
    elif score <= -0.15:
        label = "negative"
    else:
        label = "neutral"

    return SentimentResult(
        label=label,
        score=score,
        positive_count=positive_count,
        negative_count=negative_count,
    )


def classify_emotions(text: str) -> dict[str, int]:
    words = _tokenize(text)
    return {
        emotion: sum(word in terms for word in words)
        for emotion, terms in EMOTION_WORDS.items()
    }


def detect_mood(text: str) -> str:
    emotions = classify_emotions(text)
    highest_count = max(emotions.values(), default=0)
    if highest_count:
        return next(
            emotion for emotion, count in emotions.items()
            if count == highest_count
        )

    return analyze_sentiment(text).label


def analyze_trends(texts: Iterable[str]) -> dict[str, object]:
    scores = [analyze_sentiment(text).score for text in texts]
    if len(scores) < 2:
        return {
            "trend": "insufficient_data",
            "average": round(sum(scores) / len(scores), 2) if scores else None,
            "change": None,
            "count": len(scores),
            "scores": tuple(scores),
        }

    split = max(1, len(scores) // 2)
    earlier_mean = sum(scores[:split]) / split
    later_mean = sum(scores[split:]) / (len(scores) - split)
    change = later_mean - earlier_mean
    if change > 0.15:
        trend = "improving"
    elif change < -0.15:
        trend = "declining"
    else:
        trend = "stable"

    return {
        "trend": trend,
        "average": round(sum(scores) / len(scores), 2),
        "change": round(change, 2),
        "count": len(scores),
        "scores": tuple(scores),
    }


def _tokenize(text: str) -> list[str]:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return [word.casefold() for word in WORD_PATTERN.findall(text)]


def _is_negated(words: list[str], index: int) -> bool:
    return any(word in NEGATIONS for word in words[max(0, index - 3):index])
