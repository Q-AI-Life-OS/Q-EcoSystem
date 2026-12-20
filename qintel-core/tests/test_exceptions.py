from qcore.exceptions import ConfigurationError, QCoreError, ValidationError


def test_exception_hierarchy():
    assert issubclass(ConfigurationError, QCoreError)
    assert issubclass(ValidationError, QCoreError)
