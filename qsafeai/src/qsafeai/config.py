import os
from collections.abc import Mapping
from typing import Any


class Config:
    """A small configuration container with mapping and environment support."""

    def __init__(self, **kwargs: Any):
        self._values = dict(kwargs)

    @classmethod
    def from_mapping(cls, values: Mapping[str, Any]) -> "Config":
        if not isinstance(values, Mapping):
            raise TypeError("values must be a mapping")
        return cls(**dict(values))

    @classmethod
    def from_env(
        cls, prefix: str = "", *, required: tuple[str, ...] = ()
    ) -> "Config":
        if not isinstance(prefix, str):
            raise TypeError("prefix must be a string")

        normalized_prefix = prefix.upper()
        values = {
            key[len(normalized_prefix):].lower() if normalized_prefix else key.lower(): value
            for key, value in os.environ.items()
            if not normalized_prefix or key.upper().startswith(normalized_prefix)
        }
        missing = [key for key in required if key not in values]
        if missing:
            raise KeyError(
                f"missing required environment variables: {', '.join(missing)}"
            )
        return cls(**values)

    def get(self, key: str, default: Any = None) -> Any:
        self._validate_key(key)
        return self._values.get(key, default)

    def require(self, key: str) -> Any:
        self._validate_key(key)
        if key not in self._values:
            raise KeyError(f"missing required configuration key: {key}")
        return self._values[key]

    def set(self, key: str, value: Any) -> None:
        self._validate_key(key)
        self._values[key] = value

    def to_dict(self) -> dict[str, Any]:
        return dict(self._values)

    @staticmethod
    def _validate_key(key: str) -> None:
        if not isinstance(key, str) or not key:
            raise TypeError("configuration keys must be non-empty strings")
