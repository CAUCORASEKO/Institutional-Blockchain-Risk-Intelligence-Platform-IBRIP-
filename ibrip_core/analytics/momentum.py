from typing import List, Dict


def compute_pressure_delta(
    snapshots: List[Dict],
    window: int = 3,
) -> Dict:
    """
    Computes pressure delta over last N snapshots.
    """

    if len(snapshots) < window + 1:
        return {
            "delta": 0.0,
            "direction": "INSUFFICIENT_DATA",
        }

    recent = snapshots[-1]["pressure"]["pressure_score"]
    past = snapshots[-(window + 1)]["pressure"]["pressure_score"]

    delta = recent - past

    if delta > 0:
        direction = "INCREASING"
    elif delta < 0:
        direction = "DECREASING"
    else:
        direction = "FLAT"

    return {
        "delta": round(delta, 2),
        "direction": direction,
    }