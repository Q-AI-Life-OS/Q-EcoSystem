from qcore.patterns import (
    PROMPT_INJECTION_PATTERNS,
    JAILBREAK_PATTERNS
)


def detect_prompt_injection(text: str) -> bool:
    text = text.lower()

    return any(
        pattern in text
        for pattern in PROMPT_INJECTION_PATTERNS
    )


def detect_jailbreak(text: str) -> bool:
    text = text.lower()

    return any(
        pattern in text
        for pattern in JAILBREAK_PATTERNS
    )s