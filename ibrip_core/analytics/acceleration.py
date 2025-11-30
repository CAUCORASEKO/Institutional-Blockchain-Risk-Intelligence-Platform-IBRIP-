from typing import List, Dict


def compute_pressure_acceleration(
    snapshots: List[Dict],
) -> Dict:
    """
    Detects second derivative (acceleration) of institutional pressure.
    """

    if len(snapshots) < 4:
        return {
            "acceleration": 0.0,
            "signal": "INSUFFICIENT_DATA",
        }

    p1 = snapshots[-4]["pressure"]["pressure_score"]
    p2 = snapshots[-3]["pressure"]["pressure_score"]
    p3 = snapshots[-2]["pressure"]["pressure_score"]
    p4 = snapshots[-1]["pressure"]["pressure_score"]

    first_diff_1 = p2 - p1
    first_diff_2 = p3 - p2
    first_diff_3 = p4 - p3

    acceleration = first_diff_3 - first_diff_2

    if acceleration > 5:
        signal = "STRONG_ACCELERATION"
    elif acceleration > 0:
        signal = "WEAK_ACCELERATION"
    elif acceleration < 0:
        signal = "DECELERATION"
    else:
        signal = "FLAT"

    return {
        "acceleration": round(acceleration, 2),
        "signal": signal,
    }