from qsafeai.config import Config


def test_config_get():
    config = Config(name="Q")
    assert config.get("name") == "Q"
