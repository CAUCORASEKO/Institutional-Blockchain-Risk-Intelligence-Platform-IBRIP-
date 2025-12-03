def build_institutional_stress_scenarios(snapshot: dict) -> dict:
    """
    Simulates forward institutional stress scenarios based on
    pressure, risk, momentum and entity persistence.
    """

    pressure = snapshot["pressure"]["pressure_score"]
    risk = snapshot["risk"]["institutional_risk_score"]
    momentum = snapshot["momentum"]["confidence_delta"]
    entities = snapshot["entity_consistency"]["consistent"]

    scenarios = {}

    # Scenario 1 — Pressure continuation
    scenarios["pressure_continuation_48h"] = {
        "likelihood": "HIGH" if pressure > 50 else "MEDIUM",
        "description": "Institutional pressure persists for 48h",
        "risk_level": "ELEVATED" if pressure > 60 else "MODERATE",
    }

    # Scenario 2 — Coordination escalation
    scenarios["coordination_escalation"] = {
        "triggered": entities and pressure > 55,
        "risk_level": "CRITICAL" if entities and risk > 60 else "ELEVATED",
        "description": "Entity clustering evolves into coordinated execution",
    }

    # Scenario 3 — Momentum shock
    scenarios["momentum_shock"] = {
        "triggered": momentum > 10,
        "description": "Rapid change in institutional behavior velocity",
        "risk_level": "ELEVATED" if momentum > 10 else "LOW",
    }

    return scenarios