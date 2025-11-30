# ibrip_core/decision/institutional_decision.py

from typing import Dict


def compute_institutional_decision(
    *,
    institutional_state: Dict,
    alert: Dict,
    regime_confirmation: Dict,
) -> Dict:
    """
    Converts institutional intelligence into operational decisions.
    """

    if not regime_confirmation.get("confirmed"):
        return {
            "decision": "MONITOR",
            "urgency": "LOW",
            "justification": "No confirmed institutional regime",
        }

    if alert["alert_level"] in {"HIGH", "CRITICAL"}:
        return {
            "decision": "REDUCE_EXPOSURE",
            "urgency": "HIGH",
            "justification": "Confirmed regime with elevated alert",
        }

    if institutional_state["institutional_pressure"] in {"ELEVATED", "HIGH"}:
        return {
            "decision": "PREPARE_HEDGE",
            "urgency": "MEDIUM",
            "justification": "Confirmed regime with rising institutional pressure",
        }

    return {
        "decision": "MONITOR",
        "urgency": "MEDIUM",
        "justification": "Confirmed regime under observation",
    }