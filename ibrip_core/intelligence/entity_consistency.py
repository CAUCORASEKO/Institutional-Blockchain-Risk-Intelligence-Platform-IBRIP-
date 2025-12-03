# ibrip_core/intelligence/entity_consistency.py

from typing import Dict, List


def build_entity_consistency(
    *,
    history_snapshots: List[Dict],
    min_days: int = 2,
) -> Dict:
    """
    Measures persistence of institutional entity presence
    across multiple daily windows.

    This is a proto-institutional confirmation signal.
    """

    if len(history_snapshots) < min_days:
        return {
            "consistent": False,
            "days_observed": len(history_snapshots),
            "signal": "INSUFFICIENT_DATA",
            "confidence": 0.0,
        }

    days_with_entities = sum(
        1 for snap in history_snapshots
        if snap.get("entity_count", 0) > 0
    )

    consistency_ratio = days_with_entities / len(history_snapshots)

    if days_with_entities >= min_days:
        signal = "CONSISTENT_ENTITY_PRESENCE"
    elif days_with_entities > 0:
        signal = "INTERMITTENT_ENTITY_PRESENCE"
    else:
        signal = "NO_ENTITY_PRESENCE"

    return {
        "consistent": days_with_entities >= min_days,
        "days_observed": days_with_entities,
        "window_days": len(history_snapshots),
        "consistency_ratio": round(consistency_ratio, 2),
        "signal": signal,
        "confidence": round(min(consistency_ratio * 1.2, 1.0), 2),
    }