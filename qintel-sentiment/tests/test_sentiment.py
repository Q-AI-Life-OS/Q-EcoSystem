import pytest

from qintel_sentiment import (
    analyze_sentiment,
    analyze_trends,
    classify_emotions,
    detect_mood,
)


def test_sentiment_polarity_and_score():
    positive = analyze_sentiment("I feel happy and grateful.")
    negative = analyze_sentiment("I feel sad and worried.")
    neutral = analyze_sentiment("The meeting starts at noon.")

    assert positive.label == "positive"
    assert positive.score > 0
    assert negative.label == "negative"
    assert negative.score < 0
    assert neutral.label == "neutral"
    assert neutral.score == 0


def test_negation_reverses_known_sentiment():
    assert analyze_sentiment("I am not happy.").label == "negative"
    assert analyze_sentiment("I am not sad.").label == "positive"


def test_emotion_classification_and_mood_detection():
    emotions = classify_emotions("I feel happy, grateful, and calm.")

    assert emotions["joy"] == 1
    assert emotions["gratitude"] == 1
    assert emotions["calm"] == 1
    assert detect_mood("I feel worried and anxious.") == "fear"
    assert detect_mood("A routine note with no emotion words.") == "neutral"


def test_analyze_improving_and_insufficient_trends():
    result = analyze_trends([
        "I feel sad.",
        "I feel worried.",
        "I feel hopeful.",
        "I feel happy.",
    ])
    insufficient = analyze_trends(["A neutral note."])

    assert result["trend"] == "improving"
    assert result["count"] == 4
    assert insufficient["trend"] == "insufficient_data"
    assert insufficient["change"] is None


def test_text_inputs_must_be_strings():
    with pytest.raises(TypeError, match="text must be a string"):
        analyze_sentiment(None)
