from qcore.validation import is_email, is_not_empty, is_url


def test_valid_email():
    assert is_email("test@example.com")


def test_invalid_email():
    assert not is_email("not-an-email")
    assert not is_email("")
    assert not is_email(None)  # type: ignore[arg-type]


def test_url_validation():
    assert is_url("https://example.com/path")
    assert is_url("http://localhost:8080")
    assert not is_url("example.com")
    assert not is_url("ftp://example.com")


def test_non_empty_validation():
    assert is_not_empty("value")
    assert is_not_empty([1])
    assert not is_not_empty("")
    assert not is_not_empty("   ")
    assert not is_not_empty([])
    assert not is_not_empty(None)