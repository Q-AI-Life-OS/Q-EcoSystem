from datetime import date

import pytest

from qintel_journals import (
    JournalEntry,
    MoodEntry,
    analyze_trends,
    extract_themes,
    generate_reflection,
    track_mood,
)


def test_extract_themes():
    themes = extract_themes(
        "A quiet walk helped my anxiety. The garden was calm and the walk felt peaceful.",
        limit=3,
    )

    assert "walk" in themes
    assert len(themes) == 3


def test_track_mood_sorts_latest_by_date():
    summary = track_mood([
        MoodEntry(2, date(2026, 1, 2)),
        MoodEntry(4, date(2026, 1, 1)),
    ])

    assert summary["count"] == 2
    assert summary["average"] == 3.0
    assert summary["latest"] == 2
    assert summary["minimum"] == 2
    assert summary["maximum"] == 4


def test_analyze_improving_trend():
    result = analyze_trends([
        JournalEntry("worried", mood=2, created_at=date(2026, 1, 1)),
        JournalEntry("hopeful", mood=4, created_at=date(2026, 1, 2)),
        JournalEntry("calm", mood=5, created_at=date(2026, 1, 3)),
    ])

    assert result["trend"] == "improving"
    assert result["count"] == 3


def test_analyze_trends_with_insufficient_data():
    result = analyze_trends([
        JournalEntry("quiet", mood=3, created_at=date(2026, 1, 1)),
    ])

    assert result["trend"] == "insufficient_data"
    assert result["change"] is None


def test_generate_reflection():
    result = generate_reflection("I enjoyed a walk and felt calm.")

    assert "Consider" in result
    assert "walk" in result or "calm" in result


def test_empty_mood_summary():
    assert track_mood([])["average"] is None


def test_entry_validation():
    with pytest.raises(ValueError):
        JournalEntry(" ")
    with pytest.raises(ValueError):
        MoodEntry(6)
