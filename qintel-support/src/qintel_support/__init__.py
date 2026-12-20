"""Customer-support ticket classification and triage."""

from qintel_support.analysis import (
    TicketAnalysis,
    analyze_ticket,
    classify_ticket,
    recommend_action,
    score_priority,
)

__all__ = [
    "TicketAnalysis",
    "analyze_ticket",
    "classify_ticket",
    "recommend_action",
    "score_priority",
]
