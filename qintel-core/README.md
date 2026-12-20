# qintel-core

Shared building blocks for the Q Intelligence ecosystem.

## Features

- `Config` for in-memory, mapping-based, and environment-based configuration
- Validation helpers for email addresses, URLs, and non-empty values
- Consistent logging setup
- Shared exception types

## Installation

```bash
pip install qintel-core
```

## Usage

```python
from qcore import Config, is_email, is_url

config = Config.from_env("QINTEL_", required=("api_url",))
api_url = config.require("api_url")

assert is_url(api_url)
assert is_email("test@example.com")
```

For application code:

```python
from qcore import ConfigurationError, QCoreError
```

## Status

Early development (v0.0.2).

Part of the Q Intelligence ecosystem:

- qintel-safeai
- qintel-redact
- qintel-support
- qintel-journals
- qintel-sentiment
- qintel-models
- qintel-integrations
- qintel-cli
- qintel-wellbeing