from qcore.patterns import (
    PROMPT_INJECTION_PATTERNS
)


def test_patterns_exist():

    assert len(
        PROMPT_INJECTION_PATTERNS
    ) > 0