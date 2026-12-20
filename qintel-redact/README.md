# qintel-redact

Privacy and PII redaction toolkit.

## Features

- Detect and redact email addresses
- Detect and redact phone numbers
- Detect and redact payment-card numbers using the Luhn check
- Detect and redact UK NHS numbers using the official checksum
- GDPR-oriented text classification and redaction reporting

## Installation

```bash
pip install qintel-redact
```

## Usage

```python
from qintel_redact import redact_text

result = redact_text(
    "Email jane@example.com or call 020 7946 0958.",
)

print(result.text)
# Email [EMAIL] or call [PHONE].

print(result.detected)
# {"email": 1, "phone": 1, "credit_card": 0, "nhs_number": 0}
```

Use the specialist functions for boolean or text-only operations:

```python
from qintel_redact import detect_email, detect_phone, redact_credit_cards
```

## Status

Early development (v0.0.2).