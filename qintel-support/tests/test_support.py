import pytest

from qintel_support import (
    analyze_ticket,
    classify_ticket,
    recommend_action,
    score_priority,
)


def test_classifies_common_ticket_topics():
    assert classify_ticket("I was charged twice for my subscription.") == "billing"
    assert classify_ticket("I cannot sign in to my account.") == "account"
    assert classify_ticket("The app crashes with an error.") == "technical"
    assert classify_ticket("My package tracking has not updated.") == "shipping"
    assert classify_ticket("I need a refund.") == "refund"
    assert classify_ticket("I have a question.") == "general"


def test_security_and_urgent_terms_raise_priority():
    text = "Urgent security breach: our service is down."

    assert classify_ticket(text) == "security"
    score, level = score_priority(text)
    assert score >= 75
    assert level == "urgent"


def test_ticket_analysis_includes_sentiment_and_recommendation():
    result = analyze_ticket("Urgent: I am very worried, the service is down.")

    assert result.sentiment == "negative"
    assert result.priority == "urgent"
    assert "human support agent" in result.suggested_action


def test_recommend_action_rejects_unknown_values():
    with pytest.raises(ValueError, match="unsupported ticket category"):
        recommend_action("unknown", "low")


def test_ticket_text_must_be_nonempty_string():
    with pytest.raises(ValueError, match="must not be empty"):
        analyze_ticket("  ")
    with pytest.raises(TypeError, match="must be a string"):
        classify_ticket(None)
