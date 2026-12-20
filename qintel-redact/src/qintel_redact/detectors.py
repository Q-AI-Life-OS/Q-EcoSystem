import re
from typing import Iterable


EMAIL_PATTERN = re.compile(
    r"(?<![\w.+-])([A-Z0-9.!#$%&'*+/=?^_`{|}~-]+@[A-Z0-9-]+(?:\.[A-Z0-9-]+)+)",
    re.IGNORECASE,
)

PHONE_PATTERN = re.compile(
    r"(?<!\w)(?:\+?44[\s.-]?|0)(?:\d(?:[\s.-]?\d){9,10})(?!\w)"
)

CREDIT_CARD_PATTERN = re.compile(
    r"(?<!\d)(?:\d[ -]?){12,18}\d(?!\d)"
)

NHS_PATTERN = re.compile(r"(?<!\d)(\d{3}\s?\d{3}\s?\d{4})(?!\d)")


def _luhn_check(value: str) -> bool:
    digits = [int(character) for character in value if character.isdigit()]
    if not 13 <= len(digits) <= 19:
        return False

    total = 0
    parity = len(digits) % 2
    for index, digit in enumerate(digits):
        if index % 2 == parity:
            digit *= 2
            if digit > 9:
                digit -= 9
        total += digit
    return total % 10 == 0


def _nhs_checksum(value: str) -> bool:
    digits = [int(character) for character in value if character.isdigit()]
    if len(digits) != 10:
        return False
    weighted_total = sum(digit * (10 - index) for index, digit in enumerate(digits[:9]))
    remainder = 11 - (weighted_total % 11)
    check_digit = 0 if remainder == 11 else 10 if remainder == 10 else remainder
    return check_digit == digits[-1]


def detect_email(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return bool(EMAIL_PATTERN.search(text))


def detect_phone(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return any(_looks_like_phone(match.group(0)) for match in PHONE_PATTERN.finditer(text))


def detect_credit_card(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return any(_luhn_check(match.group(0)) for match in CREDIT_CARD_PATTERN.finditer(text))


def detect_nhs_number(text: str) -> bool:
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    return any(_nhs_checksum(match.group(0)) for match in NHS_PATTERN.finditer(text))


def find_emails(text: str) -> list[str]:
    return [match.group(0) for match in EMAIL_PATTERN.finditer(text)]


def find_phones(text: str) -> list[str]:
    return [
        match.group(0)
        for match in PHONE_PATTERN.finditer(text)
        if _looks_like_phone(match.group(0))
    ]


def find_credit_cards(text: str) -> list[str]:
    return [
        match.group(0)
        for match in CREDIT_CARD_PATTERN.finditer(text)
        if _luhn_check(match.group(0))
    ]


def find_nhs_numbers(text: str) -> list[str]:
    return [
        match.group(0)
        for match in NHS_PATTERN.finditer(text)
        if _nhs_checksum(match.group(0))
    ]


def _looks_like_phone(value: str) -> bool:
    digits = re.sub(r"\D", "", value)
    if digits.startswith("44"):
        digits = digits[2:]
    return 10 <= len(digits) <= 11
