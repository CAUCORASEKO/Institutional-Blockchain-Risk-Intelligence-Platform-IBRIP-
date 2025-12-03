# ibrip_core/intelligence/institutional_risk_heatmap.py

def _risk_level(score: int) -> str:
    if score >= 75:
        return "CRITICAL"
    if score >= 55:
        return "ELEVATED"
    if score >= 35:
        return "MODERATE"
    return "LOW"


def build_institutional_risk_heatmap(snapshot: dict) -> dict:
    """
    Translates low-level metrics into bank-grade risk buckets.
    """

    pressure = snapshot["pressure"]
    risk = snapshot["risk"]
    state = snapshot["institutional_state"]
    entities = snapshot.get("entity_consistency", {})

    # ----------------------------
    # Execution Risk
    # ----------------------------
    execution_score = pressure["pressure_score"]
    execution = {
        "score": execution_score,
        "level": _risk_level(execution_score),
        "drivers": pressure.get("signals", []),
    }

    # ----------------------------
    # Concentration Risk
    # ----------------------------
    concentration_score = 40 if state["institutional_presence"] else 20
    concentration = {
        "score": concentration_score,
        "level": _risk_level(concentration_score),
        "drivers": risk.get("drivers", []),
    }

    # ----------------------------
    # Coordination Risk
    # ----------------------------
    coord_score = 60 if entities.get("consistent") else 20
    coordination = {
        "score": coord_score,
        "level": _risk_level(coord_score),
        "drivers": [entities.get("signal", "No coordination detected")],
    }

    # ----------------------------
    # Volatility Risk (derived)
    # ----------------------------
    volatility_score = int(
        (pressure["pressure_score"] + risk["institutional_risk_score"]) / 2
    )
    volatility = {
        "score": volatility_score,
        "level": _risk_level(volatility_score),
        "drivers": ["Pressure / risk convergence"],
    }

    # ----------------------------
    # Overall
    # ----------------------------
    overall_score = int(
        (execution_score + concentration_score + coord_score + volatility_score) / 4
    )

    overall = {
        "level": _risk_level(overall_score),
        "confidence": round(state["confidence"], 2),
    }

    return {
        "Execution Risk": execution,
        "Concentration Risk": concentration,
        "Coordination Risk": coordination,
        "Volatility Risk": volatility,
        "Overall Institutional Risk": overall,
    }