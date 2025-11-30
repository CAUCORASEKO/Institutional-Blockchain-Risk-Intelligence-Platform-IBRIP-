# ibrip_core/timeline/institutional_timeline.py

from typing import Dict, List
from datetime import datetime


class InstitutionalTimeline:
    def __init__(self):
        self.snapshots: List[Dict] = []

    def add_snapshot(self, snapshot: Dict):
        snapshot["recorded_at"] = datetime.utcnow().isoformat()
        self.snapshots.append(snapshot)

    def last(self) -> Dict | None:
        if not self.snapshots:
            return None
        return self.snapshots[-1]

    def recent(self, n: int = 5) -> List[Dict]:
        return self.snapshots[-n:]