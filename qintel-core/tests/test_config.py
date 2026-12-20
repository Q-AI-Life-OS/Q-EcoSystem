from qcore.config import Config


def test_config_get():
    config = Config(name="Q")
    assert config.get("name") == "Q"


def test_config_set_and_to_dict():
    config = Config(name="Q")
    config.set("environment", "test")

    values = config.to_dict()
    assert values == {"name": "Q", "environment": "test"}

    values["name"] = "changed"
    assert config.get("name") == "Q"


def test_config_rejects_invalid_keys():
    config = Config()

    try:
        config.get("")
    except TypeError as exc:
        assert "non-empty strings" in str(exc)
    else:
        raise AssertionError("Expected invalid key to raise TypeError")


def test_config_from_mapping_and_require():
    config = Config.from_mapping({"name": "Q", "enabled": True})

    assert config.require("name") == "Q"
    assert config.require("enabled") is True
    assert config.get("missing", "fallback") == "fallback"


def test_config_require_rejects_missing_key():
    config = Config()

    try:
        config.require("name")
    except KeyError as exc:
        assert "missing required configuration key" in str(exc)
    else:
        raise AssertionError("Expected missing key to raise KeyError")


def test_config_from_environment(monkeypatch):
    monkeypatch.setenv("QINTEL_API_URL", "https://example.com")
    monkeypatch.setenv("QINTEL_DEBUG", "true")

    config = Config.from_env("QINTEL_", required=("api_url", "debug"))

    assert config.get("api_url") == "https://example.com"
    assert config.get("debug") == "true"