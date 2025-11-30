from typing import List, Dict
from datetime import datetime


def aggregate_institutional_window(
    snapshots: List[Dict],
    *,
    window_label: str
) -> Dict:
    """
    Aggregates multiple operational snapshots into a temporal intelligence window.
    """

    if not snapshots:
        return {}

    risk_scores = [s["risk"]["institutional_risk_score"] for s in snapshots]
    pressure_scores = [s["pressure"]["pressure_score"] for s in snapshots]
    confidences = [s["confidence"] for s in snapshots]

    iceberg_events = sum(s["iceberg_entities"] for s in snapshots)
    entity_presence = [
        s["institutional_presence"] for s in snapshots
    ]

    avg_risk = round(sum(risk_scores) / len(risk_scores), 2)
    max_pressure = max(pressure_scores)

    presence_ratio = (
        sum(1 for p in entity_presence if p) / len(entity_presence)
    )

    if max_pressure >= 70:
        state = "IMMINENT_PRESSURE"
    elif avg_risk >= 40:
        state = "BUILD_UP"
    else:
        state = "QUIET"

    return {
        "window": window_label,
        "window_start": snapshots[0]["timestamp"],
        "window_end": snapshots[-1]["timestamp"],
        "avg_risk_score": avg_risk,
        "max_pressure_score": max_pressure,
        "entity_presence_ratio": round(presence_ratio, 2),
        "iceberg_events": iceberg_events,
        "institutional_state": state,
        "confidence": round(sum(confidences) / len(confidences), 2),
        "snapshots_count": len(snapshots),
        "generated_at": datetime.utcnow().isoformat(),
    }