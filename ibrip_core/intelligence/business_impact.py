def map_business_impact(snapshot: dict) -> dict:
    """
    Maps stress signals into banking function impact.
    """

    warning = snapshot["early_warning"]["warning_level"]

    impact = {
        "Risk": "HEIGHTENED MONITORING" if warning != "WATCH" else "NORMAL",
        "Trading": "VOLATILITY PREPAREDNESS" if warning == "CRITICAL" else "MONITOR",
        "Treasury": "LIQUIDITY AWARENESS" if warning != "WATCH" else "NORMAL",
        "Compliance": "NO ACTION" if warning == "WATCH" else "OBSERVATION",
    }

    return impact