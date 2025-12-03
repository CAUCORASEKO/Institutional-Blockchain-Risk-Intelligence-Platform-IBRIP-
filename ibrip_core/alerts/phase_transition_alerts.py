# ibrip_core/alerts/phase_transition_alerts.py

from typing import Dict


def route_phase_transition_alert(
    transition: Dict,
) -> Dict:
    """
    Generates alerts based on institutional phase transitions.
    """

    if transition["transition"] == "NONE":
        return {
            "alert_level": "NONE",
            "priority": 0,
            "audience": [],
            "message": "No institutional phase transition detected",
            "recommended_action": "No action",
        }

    signal = transition.get("signal")

    if signal == "EARLY_ACCUMULATION":
        return {
            "alert_level": "EARLY_WARNING",
            "priority": 2,
            "audience": ["TRADING_DESK", "RESEARCH"],
            "message": "Early institutional accumulation detected",
            "recommended_action": (
                "Monitor accumulation zones, ETF flows, and custody inflows"
            ),
        }

    if signal == "COORDINATED_ACTIVITY":
        return {
            "alert_level": "HIGH",
            "priority": 4,
            "audience": ["TRADING_DESK", "RISK_COMMITTEE"],
            "message": "Coordinated institutional positioning detected",
            "recommended_action": (
                "Escalate to risk committee and assess exposure immediately"
            ),
        }

    if signal == "DISTRIBUTION":
        return {
            "alert_level": "WARNING",
            "priority": 3,
            "audience": ["RISK_DESK"],
            "message": "Possible institutional distribution phase detected",
            "recommended_action": (
                "Review liquidity conditions and counterparty exposure"
            ),
        }

    # Fallback
    return {
        "alert_level": "INFO",
        "priority": 1,
        "audience": ["RESEARCH"],
        "message": "Institutional activity shift detected",
        "recommended_action": "Monitor closely",
    }