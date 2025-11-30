# ibrip_core/timeline/persistence_analyzer.py

from typing import Dict, List


def analyze_pressure_persistence(
    snapshots: List[Dict],
    threshold: str = "ELEVATED",
) -> Dict:
    """
    Determines whether institutional pressure is persistent.
    """

    consecutive = 0

    for snap in reversed(snapshots):
        pressure = snap["pressure"]["pressure_level"]
        if pressure in {threshold, "HIGH"}:
            consecutive += 1
        else:
            break

    persistent = consecutive >= 3

    return {
        "persistent": persistent,
        "consecutive_blocks": consecutive,
        "interpretation": (
            "Sustained institutional pressure detected"
            if persistent
            else "No sustained pressure pattern"
        ),
    }