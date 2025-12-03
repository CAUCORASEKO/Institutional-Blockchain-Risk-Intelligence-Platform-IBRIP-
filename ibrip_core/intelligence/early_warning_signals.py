def build_early_warning_signals(snapshot: dict) -> dict:
    """
    Produces bank-friendly early warning levels.
    """

    pressure = snapshot["pressure"]["pressure_score"]
    risk = snapshot["risk"]["institutional_risk_score"]
    confidence = snapshot["institutional_confidence"]

    if pressure > 65 and risk > 60 and confidence > 0.75:
        level = "CRITICAL"
    elif pressure > 50 or risk > 50:
        level = "ELEVATED"
    else:
        level = "WATCH"

    return {
        "warning_level": level,
        "drivers": {
            "pressure": pressure,
            "risk": risk,
            "confidence": confidence,
        },
        "recommended_attention": level != "WATCH",
    }