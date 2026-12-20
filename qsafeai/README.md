# qsafeai

Small, dependency-free core utilities for Q Intelligence applications.

## Features

- In-memory, mapping-based, and environment-based configuration
- Email, URL, and non-empty value validation helpers
- Named logger setup without changing global logging configuration
- Common exception types

## Installation

```bash
pip install qsafeai
```

## Usage

```python
from qsafeai import Config, get_logger, is_email

config = Config.from_env("QSAFEAI_", required=("service_name",))
logger = get_logger(config.require("service_name"))

if not is_email("support@example.com"):
    logger.warning("Invalid support address")
```

Environment variable names matching the prefix are exposed as lowercase keys
with the prefix removed. Values remain strings; applications should parse
typed settings explicitly.

## Status

Early development (v0.0.2).
