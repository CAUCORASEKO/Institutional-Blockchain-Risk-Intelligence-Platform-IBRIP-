# ibrip_core/alerts/institutional_alerts.py

from typing import Dict


def classify_institutional_alert(
    *,
    risk_level: str,
    pressure_level: str,
    iceberg_entities: int,
    entity_count: int,
) -> Dict:
    """
    Classifies the current institutional alert state.
    """

    # Default
    alert = {
        "alert_active": False,
        "alert_type": "INSTITUTIONAL_NEUTRAL",
        "severity": "NONE",
        "message": "No abnormal institutional activity detected.",
    }

    # EARLY ACCUMULATION PRESSURE
    if pressure_level in {"MODERATE", "HIGH"} and risk_level == "LOW":
        alert.update({
            "alert_active": True,
            "alert_type": "EARLY_ACCUMULATION_PRESSURE",
            "severity": "MEDIUM",
            "message": "Institutional accumulation pressure detected without elevated risk.",
        })

    # STEALTH EXECUTION
    if iceberg_entities > 0 and pressure_level in {"MODERATE", "HIGH"}:
        alert.update({
            "alert_active": True,
            "alert_type": "STEALTH_EXECUTION_DETECTED",
            "severity": "HIGH",
            "message": "Possible stealth execution via iceberg-like behavior detected.",
        })

    # COORDINATION RISK
    if entity_count >= 5 and risk_level in {"ELEVATED", "HIGH"}:
        alert.update({
            "alert_active": True,
            "alert_type": "INSTITUTIONAL_COORDINATION_RISK",
            "severity": "CRITICAL",
            "message": "Multiple institutional entities acting in coordination.",
        })

    # PRE-MARKET STRESS
    if risk_level in {"ELEVATED", "HIGH"} and pressure_level in {"MODERATE", "HIGH"}:
        alert.update({
            "alert_active": True,
            "alert_type": "PRE_MARKET_STRESS",
            "severity": "CRITICAL",
            "message": "Elevated institutional risk and pressure ahead of market movement.",
        })

    return alert