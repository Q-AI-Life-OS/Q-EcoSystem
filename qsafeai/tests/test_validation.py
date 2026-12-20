from qsafeai.validation import is_email


def test_valid_email():
    assert is_email("test@example.com")


def test_invalid_email():
    assert not is_email("not-an-email")
