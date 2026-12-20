from dataclasses import dataclass


@dataclass
class DetectionResult:
    detected: bool
    confidence: float
    category: str