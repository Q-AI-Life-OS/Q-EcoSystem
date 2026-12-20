# qintel-sentiment

Sentiment and emotion analysis toolkit.

## Features

- Lexicon-based emotion classification
- Mood detection from explicit emotion and sentiment terms
- Sentiment scoring from -1 (negative) to +1 (positive)
- Trend analysis over an ordered sequence of texts

## Installation

```bash
pip install qintel-sentiment
```

## Usage

```python
from qintel_sentiment import (
    analyze_sentiment,
    analyze_trends,
    classify_emotions,
    detect_mood,
)

text = "I feel grateful and happy about the result."
sentiment = analyze_sentiment(text)
emotions = classify_emotions(text)
mood = detect_mood(text)
trend = analyze_trends([
    "I feel worried.",
    "I feel hopeful.",
    "I feel happy and calm.",
])
```

This package uses a small English word lexicon, not a trained model. Results
are best-effort signals; they may miss context, sarcasm, or words outside the
lexicon and should not be used as clinical assessment.

Status: Early development (v0.0.2)