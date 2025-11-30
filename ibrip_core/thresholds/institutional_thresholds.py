def evaluate_institutional_threshold(
    *,
    risk_level: str,
    pressure_level: str,
) -> dict:

    if pressure_level == "COORDINATED":
        if risk_level in {"ELEVATED", "HIGH"}:
            return {
                "alert_level": "SYSTEMIC",
                "action": "Immediate senior management review"
            }
        return {
            "alert_level": "CRITICAL",
            "action": "Immediate monitoring required"
        }

    if pressure_level == "BUILDING":
        if risk_level in {"ELEVATED", "HIGH"}:
            return {
                "alert_level": "ALERT",
                "action": "Escalate to risk committee"
            }
        return {
            "alert_level": "WATCH",
            "action": "Enhanced monitoring"
        }

    if risk_level in {"HIGH", "ELEVATED"}:
        return {
            "alert_level": "ALERT",
            "action": "Review exposure"
        }

    return {
        "alert_level": "NORMAL",
        "action": "No action required"
    }