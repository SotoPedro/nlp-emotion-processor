from datetime import datetime
from collections import Counter
from dataclasses import dataclass

@dataclass
class EmotionEntry:
    emotion: str
    timestamp: datetime
    area: str

class AnalyticsEngine:
    def __init__(self):
        self.history = []
        self.frequency = Counter()

    def save_event(self, emotion: str, area: str):
        """
        Stores the event and updates frequency in-memory.
        """
        entry = EmotionEntry(
            emotion=emotion,
            timestamp=datetime.utcnow(),
            area=area
        )
        self.history.append(entry)
        self.frequency[emotion] += 1
        
    def get_stats(self):
        return dict(self.frequency)