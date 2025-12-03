from typing import Dict, List


def compute_institutional_momentum(
    daily_snapshots: List[Dict]
) -> Dict:
    """
    Computes momentum and acceleration signals
    from historical daily institutional snapshots.
    Requires ordered snapshots (oldest → newest).
    """

    if len(daily_snapshots) < 2:
        return {
            "momentum": "INSUFFICIENT_DATA",
            "signals": [],
        }

    prev = daily_snapshots[-2]
    curr = daily_snapshots[-1]

    signals = []

    # --- Pressure delta ---
    pressure_delta = (
        curr["pressure"]["pressure_score"]
        - prev["pressure"]["pressure_score"]
    )

    if pressure_delta > 10:
        signals.append("Pressure accelerating sharply")
    elif pressure_delta > 0:
        signals.append("Pressure increasing")

    # --- Risk delta ---
    risk_delta = (
        curr["risk"]["institutional_risk_score"]
        - prev["risk"]["institutional_risk_score"]
    )

    if risk_delta > 10:
        signals.append("Institutional activity increasing rapidly")
    elif risk_delta > 0:
        signals.append("Institutional activity increasing")

    # --- Confidence ---
    confidence_delta = (
        curr["confidence"] - prev["confidence"]
        if "confidence" in curr and "confidence" in prev
        else 0
    )

    if confidence_delta > 0.1:
        signals.append("Detection confidence increasing")

    # --- Momentum classification ---
    if pressure_delta > 15 and curr["pressure"]["pressure_level"] in {"BUILDING", "HIGH"}:
        momentum = "ACCELERATING"
    elif pressure_delta > 0:
        momentum = "BUILDING"
    else:
        momentum = "STABLE"

    return {
        "momentum": momentum,
        "pressure_delta": pressure_delta,
        "risk_delta": risk_delta,
        "confidence_delta": round(confidence_delta, 2),
        "signals": signals or ["No significant momentum detected"],
    }