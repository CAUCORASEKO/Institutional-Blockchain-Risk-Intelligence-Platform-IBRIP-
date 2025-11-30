# ibrip_core/reporting/executive_summary.py

from typing import Dict


def generate_executive_summary(snapshot: Dict) -> Dict:
    """
    Produces a high-level executive summary from an operational snapshot.
    """

    state = snapshot["institutional_state"]
    risk = snapshot["risk"]
    pressure = snapshot["pressure"]
    alert = snapshot.get("alert", {})

    return {
        "headline": (
            "Institutional pressure building"
            if pressure["pressure_level"] in {"ELEVATED", "HIGH"}
            else "No institutional stress detected"
        ),
        "risk_level": risk["risk_level"],
        "pressure_level": pressure["pressure_level"],
        "confidence": state["confidence"],
        "recommended_action": alert.get("recommended_action", "Monitor"),
        "key_signal": (
            state["signals"][0]
            if state["signals"]
            else "No significant signal"
        ),
    }