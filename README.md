# Q Intelligence Ecosystem

The Q Intelligence Ecosystem is a Python monorepo of modular tools for
application safety, privacy, text analysis, journaling, and customer support.
Each package can be installed and used independently; related packages can
also be combined in an application.

## Packages

| Package | Purpose |
| --- | --- |
| [`qintel-core`](./qintel-core/README.md) | Shared configuration, validation, logging, and exception utilities. |
| [`qintel-safeai`](./qintel-safeai/README.md) | Heuristic prompt-injection, jailbreak, and secret detection with risk scoring. |
| [`qintel-redact`](./qintel-redact/README.md) | Detection and redaction helpers for email, phone, card, and NHS-number data. |
| [`qintel-sentiment`](./qintel-sentiment/README.md) | Lexicon-based sentiment scoring, emotion classification, mood detection, and trends. |
| [`qintel-journals`](./qintel-journals/README.md) | Journal themes, mood tracking, trend analysis, and reflection prompts. |
| [`qintel-support`](./qintel-support/README.md) | Support-ticket classification, sentiment-aware priority scoring, and action recommendations. |
| [`qsafeai`](./qsafeai/README.md) | Lightweight configuration, validation, logging, and exception utilities. |

> **Naming note:** `qintel-safeai` focuses on heuristic safety detection.
> `qsafeai` is a separate package of general-purpose application utilities.

## Installation

Install the package or packages your application needs from PyPI:

```bash
python -m pip install qintel-redact qintel-sentiment
```

For example:

```python
from qintel_redact import redact_text
from qintel_sentiment import analyze_sentiment

private_text = "I am happy with the service. Contact me at user@example.com."
safe_text = redact_text(private_text).text
sentiment = analyze_sentiment(safe_text)

print(safe_text)
print(sentiment.label, sentiment.score)
```

See each package README for its complete API and examples.

## Development

Packages have their own `pyproject.toml` and test suite. To work on one
package, install it in editable mode and run its tests from that package
directory. For example:

```powershell
cd qintel-sentiment
python -m pip install -e .
python -m pip install pytest
python -m pytest
```

## Important limitations

Several tools use transparent rules, patterns, or a small English lexicon,
not trained models. They can miss context, produce false positives, or fail
to recognize novel inputs. Redaction and safety detection are not guarantees
of privacy or security; sentiment and journaling features are not clinical
assessment. Review outputs and use appropriate application-level controls
for consequential decisions.

## Project status

The ecosystem is in early development. APIs and behavior may change between
releases. Package-specific release information is maintained on PyPI and in
each package's README.
