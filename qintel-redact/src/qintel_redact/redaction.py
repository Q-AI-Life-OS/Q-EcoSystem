from dataclasses import dataclass
import re
from typing import Iterable

from qintel_redact.detectors import (
    CREDIT_CARD_PATTERN,
    EMAIL_PATTERN,
    NHS_PATTERN,
    PHONE_PATTERN,
    _luhn_check,
    _nhs_checksum,
    _looks_like_phone,
)


@dataclass(frozen=True)
class RedactionResult:
    text: str
    detected: dict[str, int]
    redacted: bool


def redact_emails(text: str, replacement: str = "[EMAIL]") -> str:
    _validate_text(text)
    return EMAIL_PATTERN.sub(replacement, text)


def redact_phones(text: str, replacement: str = "[PHONE]") -> str:
    _validate_text(text)

    def replace(match: re.Match[str]) -> str:
        return replacement if _looks_like_phone(match.group(0)) else match.group(0)

    return PHONE_PATTERN.sub(replace, text)


def redact_credit_cards(text: str, replacement: str = "[CARD]") -> str:
    _validate_text(text)

    def replace(match: re.Match[str]) -> str:
        return replacement if _luhn_check(match.group(0)) else match.group(0)

    return CREDIT_CARD_PATTERN.sub(replace, text)


def redact_nhs_numbers(text: str, replacement: str = "[NHS]") -> str:
    _validate_text(text)

    def replace(match: re.Match[str]) -> str:
        return replacement if _nhs_checksum(match.group(0)) else match.group(0)

    return NHS_PATTERN.sub(replace, text)


def redact_text(text: str) -> RedactionResult:
    _validate_text(text)
    redacted = redact_emails(text)
    redacted = redact_phones(redacted)
    redacted = redact_credit_cards(redacted)
    redacted = redact_nhs_numbers(redacted)

    from qintel_redact.detectors import (
        find_credit_cards,
        find_emails,
        find_nhs_numbers,
        find_phones,
    )

    detected = {
        "email": len(find_emails(text)),
        "phone": len(find_phones(text)),
        "credit_card": len(find_credit_cards(text)),
        "nhs_number": len(find_nhs_numbers(text)),
    }
    return RedactionResult(
        text=redacted,
        detected=detected,
        redacted=redacted != text,
    )


def gdpr_report(text: str) -> dict[str, object]:
    """Provide a lightweight detection report for GDPR-oriented workflows."""
    _validate_text(text)
    result = redact_text(text)
    categories = [name for name, count in result.detected.items() if count > 0]
    return {
        "contains_personal_data": bool(categories),
        "detected_categories": categories,
        "detected_counts": dict(result.detected),
        "redacted_text": result.text,
    }


def _validate_text(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
