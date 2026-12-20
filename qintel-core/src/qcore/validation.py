import re
from urllib.parse import urlparse

EMAIL_PATTERN = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


def is_email(value: str) -> bool:
    if not isinstance(value, str) or not value or len(value) > 254:
        return False
    return bool(EMAIL_PATTERN.fullmatch(value.strip()))


def is_url(value: str) -> bool:
    if not isinstance(value, str) or not value:
        return False
    try:
        parsed = urlparse(value.strip())
    except ValueError:
        return False
    return parsed.scheme in {"http", "https"} and bool(parsed.netloc)


def is_not_empty(value: object) -> bool:
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, tuple, dict, set)):
        return bool(value)
    return True