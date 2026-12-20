from qcore.logging import get_logger


def test_logger_creation():
    logger = get_logger("test")
    assert logger.name == "test"


def test_logger_rejects_invalid_name():
    try:
        get_logger("")
    except ValueError as exc:
        assert "non-empty" in str(exc)
    else:
        raise AssertionError("Expected invalid logger name to raise ValueError")