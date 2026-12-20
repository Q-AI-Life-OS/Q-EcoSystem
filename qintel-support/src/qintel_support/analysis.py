from dataclasses import dataclass
import re

from qintel_sentiment import analyze_sentiment


CATEGORY_TERMS = {
    "billing": {
        "billing", "charge", "charged", "invoice", "payment", "price",
        "subscription",
    },
    "refund": {"refund", "return", "cancel", "cancellation"},
    "account": {"account", "login", "password", "profile"},
    "technical": {
        "bug", "crash", "error", "failed", "failure", "install", "issue",
        "broken",
    },
    "shipping": {
        "delivery", "shipping", "shipment", "tracking", "package", "order",
    },
}

PHRASE_TERMS = {
    "account": ("sign in", "locked out"),
    "technical": ("not working", "does not work", "can't connect"),
    "shipping": ("arrive late", "not arrived"),
    "refund": ("money back",),
}

URGENT_TERMS = {
    "asap", "emergency", "immediately", "urgent", "outage",
}
IMPACT_TERMS = {
    "blocked", "cannot", "down", "inaccessible", "locked", "unavailable",
}
SENSITIVE_TERMS = {
    "breach", "chargeback", "data loss", "fraud", "security",
}
CATEGORY_ORDER = ("security", "billing", "refund", "account", "technical", "shipping")


@dataclass(frozen=True)
class TicketAnalysis:
    category: str
    sentiment: str
    sentiment_score: float
    priority_score: int
    priority: str
    suggested_action: str


def classify_ticket(text: str) -> str:
    normalized, words = _prepare_text(text)
    scores = {
        category: sum(word in terms for word in words)
        + sum(phrase in normalized for phrase in PHRASE_TERMS.get(category, ()))
        for category, terms in CATEGORY_TERMS.items()
    }

    if _contains_any(SENSITIVE_TERMS, normalized, words):
        return "security"
    highest = max(scores.values(), default=0)
    if highest == 0:
        return "general"
    return next(
        category
        for category in CATEGORY_ORDER
        if category in scores and scores[category] == highest
    )


def score_priority(text: str) -> tuple[int, str]:
    normalized, words = _prepare_text(text)
    score = 0
    if _contains_any(URGENT_TERMS, normalized, words):
        score += 40
    if _contains_any(IMPACT_TERMS, normalized, words):
        score += 25
    if _contains_any(SENSITIVE_TERMS, normalized, words):
        score += 35
    if analyze_sentiment(text).score < -0.25:
        score += 15

    score = min(score, 100)
    if score >= 75:
        level = "urgent"
    elif score >= 50:
        level = "high"
    elif score >= 25:
        level = "normal"
    else:
        level = "low"
    return score, level


def recommend_action(category: str, priority: str) -> str:
    if category not in (*CATEGORY_ORDER, "general"):
        raise ValueError(f"unsupported ticket category: {category}")
    if priority not in {"low", "normal", "high", "urgent"}:
        raise ValueError(f"unsupported priority: {priority}")

    if priority in {"high", "urgent"}:
        return "Escalate to a human support agent for review."
    actions = {
        "security": "Route to the security response team for review.",
        "billing": "Route to the billing support queue.",
        "refund": "Route to the refunds support queue.",
        "account": "Route to the account support queue.",
        "technical": "Route to the technical support queue.",
        "shipping": "Route to the shipping support queue.",
        "general": "Assign to the general support queue.",
    }
    return actions[category]


def analyze_ticket(text: str) -> TicketAnalysis:
    _prepare_text(text)
    sentiment = analyze_sentiment(text)
    category = classify_ticket(text)
    priority_score, priority = score_priority(text)
    return TicketAnalysis(
        category=category,
        sentiment=sentiment.label,
        sentiment_score=sentiment.score,
        priority_score=priority_score,
        priority=priority,
        suggested_action=recommend_action(category, priority),
    )


def _prepare_text(text: str) -> tuple[str, list[str]]:
    if not isinstance(text, str):
        raise TypeError("ticket text must be a string")
    normalized = text.casefold().strip()
    if not normalized:
        raise ValueError("ticket text must not be empty")
    words = re.findall(r"[a-z]+", normalized)
    return normalized, words


def _contains_any(terms: set[str], normalized: str, words: list[str]) -> bool:
    return any(
        term in normalized if " " in term else term in words
        for term in terms
    )
