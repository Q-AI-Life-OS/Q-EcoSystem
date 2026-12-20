from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass(frozen=True)
class JournalEntry:
    text: str
    mood: Optional[float] = None
    created_at: Optional[date] = None

    def __post_init__(self) -> None:
        if not isinstance(self.text, str) or not self.text.strip():
            raise ValueError("journal text must be a non-empty string")
        if self.mood is not None:
            if not isinstance(self.mood, (int, float)):
                raise TypeError("mood must be numeric")
            if not 1 <= float(self.mood) <= 5:
                raise ValueError("mood must be between 1 and 5")


@dataclass(frozen=True)
class MoodEntry:
    score: float
    recorded_at: Optional[date] = None

    def __post_init__(self) -> None:
        if not isinstance(self.score, (int, float)):
            raise TypeError("mood score must be numeric")
        if not 1 <= float(self.score) <= 5:
            raise ValueError("mood score must be between 1 and 5")
