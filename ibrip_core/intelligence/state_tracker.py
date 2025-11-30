# ibrip_core/intelligence/state_tracker.py

from typing import List, Dict


def update_institutional_state_history(
    *,
    previous_snapshots: List[Dict],
    current_snapshot: Dict,
    window: int = 5,
) -> Dict:
    """
    Tracks institutional behavior over time and detects
    early pressure formation.
    """

    # Keep rolling window
    history = (previous_snapshots + [current_snapshot])[-window:]

    signals = []

    if len(history) < 2:
        return {
            "tracked": False,
            "signals": ["Insufficient history"],
            "pressure_trend": "UNKNOWN",
        }

    pressures = [
        s["pressure"]["pressure_score"]
        for s in history
        if "pressure" in s
    ]

    confidences = [
        s.get("confidence", 0)
        for s in history
    ]

    # --- Pressure acceleration ---
    if pressures[-1] > pressures[-2]:
        signals.append("Institutional pressure increasing")

    if len(pressures) >= 3 and pressures[-1] > pressures[-3]:
        signals.append("Sustained pressure acceleration")

    # --- Confidence maturation ---
    if confidences[-1] > max(confidences[:-1], default=0):
        signals.append("Institutional signal strengthening")

    pressure_trend = (
        "UP"
        if pressures[-1] > pressures[0]
        else "FLAT"
    )

    return {
        "tracked": True,
        "pressure_trend": pressure_trend,
        "signals": signals or ["No early institutional pressure detected"],
    }