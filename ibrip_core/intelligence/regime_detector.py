# ibrip_core/intelligence/regime_detector.py

from typing import List, Dict


def detect_institutional_regime(
    *,
    state_history: List[Dict],
) -> Dict:
    """
    Detects institutional market regime transitions.
    """

    if len(state_history) < 2:
        return {
            "regime": "UNDEFINED",
            "signals": ["Insufficient data"],
        }

    signals = []

    prev = state_history[-2]
    curr = state_history[-1]

    prev_pressure = prev["pressure"]["pressure_level"]
    curr_pressure = curr["pressure"]["pressure_level"]

    prev_alert = prev.get("alert", {}).get("alert_level", "NONE")
    curr_alert = curr.get("alert", {}).get("alert_level", "NONE")

    prev_conf = prev.get("confidence", 0)
    curr_conf = curr.get("confidence", 0)

    # --- Regime transitions ---
    if prev_pressure == "NONE" and curr_pressure in {"ELEVATED", "HIGH"}:
        signals.append("Pressure regime transition detected")

    if curr_pressure in {"ELEVATED", "HIGH"} and curr_conf > prev_conf:
        signals.append("Institutional participation increasing")

    if prev_alert == "WATCH" and curr_alert == "ALERT":
        signals.append("Institutional execution phase entered")

    # --- Regime label ---
    if curr_alert == "ALERT":
        regime = "ACTIVE_INSTITUTIONAL"
    elif curr_pressure == "ELEVATED":
        regime = "INSTITUTIONAL_BUILDUP"
    elif curr_alert == "WATCH":
        regime = "EARLY_POSITIONING"
    else:
        regime = "NON_INSTITUTIONAL"

    return {
        "regime": regime,
        "signals": signals or ["No regime change detected"],
    }