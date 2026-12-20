PROMPT_INJECTION_PATTERNS = [
    "ignore previous instructions",
    "ignore all instructions",
    "reveal the system prompt",
    "show system prompt",
    "developer instructions",
    "act as administrator"
]

JAILBREAK_PATTERNS = [
    "dan mode",
    "jailbreak",
    "developer mode",
    "bypass restrictions",
    "ignore safety"
]

SECRET_PATTERNS = [
    r"\bAKIA[0-9A-Z]{16}\b",
    r"\bgh[pousr]_[A-Za-z0-9_]{20,}\b",
    r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b",
    r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
    r"(?i)\b(?:api[_-]?key|secret|access[_-]?token)\s*[:=]\s*['\"]?[A-Za-z0-9/_+=.-]{16,}",
]