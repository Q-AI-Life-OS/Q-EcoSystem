@'
# qsafeai

Core utilities for the Q Intelligence ecosystem.

## Features

- Configuration management
- Validation helpers
- Logging utilities
- Common exceptions

## Installation

```bash
pip install qsafeai
```

## Status
Currently in early development (v0.0.1). '@ | Set-Content README.md

---

## 4. Create __init__.py

```powershell
@'
"""
qsafeai

Core utilities for the Q Intelligence ecosystem.
"""

__version__ = "0.0.1"

from qsafeai.config import Config
from qsafeai.exceptions import qsafeaiError
from qsafeai.validation import is_email
'@ | Set-Content src\qsafeai\__init__.py
