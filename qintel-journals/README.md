# qintel-journals

Journal analysis and wellbeing insights toolkit.

## Features

- Extract recurring themes from journal text
- Analyze mood trends over time
- Generate a short reflection from a journal entry
- Track and summarize mood scores

## Installation

```bash
pip install qintel-journals
```

## Usage

```python
from datetime import date

from qintel_journals import (
    JournalEntry,
    MoodEntry,
    analyze_trends,
    extract_themes,
    generate_reflection,
    track_mood,
)

entries = [
    JournalEntry(
        "I enjoyed my walk and felt calm near the garden.",
        mood=4,
        created_at=date(2026, 1, 1),
    )
]

themes = extract_themes(entries[0].text)
reflection = generate_reflection(entries[0].text)
mood_summary = track_mood([MoodEntry(4, date(2026, 1, 1))])
trend = analyze_trends(entries)
```

## Status

Early development (v0.0.2).