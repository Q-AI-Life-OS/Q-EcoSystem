# qintel-support

Customer-support ticket classification and triage utilities.

## Features

- Classify tickets into common support categories
- Score ticket sentiment using `qintel-sentiment`
- Estimate priority from urgency, impact, and sentiment
- Recommend a support action without sending replies or changing tickets

## Installation

```bash
pip install qintel-support
```

## Usage

```python
from qintel_support import analyze_ticket

ticket = analyze_ticket(
    "Urgent: our account is locked and we cannot access the service."
)

print(ticket.category)
print(ticket.sentiment)
print(ticket.priority)
print(ticket.suggested_action)
```

`analyze_ticket` returns a `TicketAnalysis` with category, sentiment label and
score, priority score and level, and a suggested action. The recommendation
is advisory; this package does not contact customers or modify ticket systems.

## Limitations

Classification and priority use transparent keyword rules and a lexicon-based
sentiment signal. They can miss context or produce false positives. Review
recommendations before taking action, especially for security, billing, or
account-access issues.

Status: Early development (v0.0.2).
