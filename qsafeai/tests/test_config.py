from qsafeai.config import Config


def test_config_get():
    config = Config(name="Q")
    assert config.get("name") == "Q"


def test_config_from_mapping_and_require():
    config = Config.from_mapping({"service_name": "api"})

    assert config.require("service_name") == "api"
    assert config.get("missing", "fallback") == "fallback"


def test_config_from_env(monkeypatch):
    monkeypatch.setenv("QSAFEAI_SERVICE_NAME", "api")
    config = Config.from_env("QSAFEAI_", required=("service_name",))

    assert config.get("service_name") == "api"


def test_config_missing_required_value():
    config = Config()

    try:
        config.require("service_name")
    except KeyError as exc:
        assert "missing required configuration key" in str(exc)
    else:
        raise AssertionError("Expected missing configuration key to raise KeyError")
