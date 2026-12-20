from qcore.detector import (
    detect_prompt_injection,
    detect_jailbreak,
    detect_secret,
)


def risk_score(text: str) -> int:

    score = 0

    if detect_prompt_injection(text):
        score += 50

    if detect_jailbreak(text):
        score += 50

    if detect_secret(text):
        score += 50

    return min(score, 100)