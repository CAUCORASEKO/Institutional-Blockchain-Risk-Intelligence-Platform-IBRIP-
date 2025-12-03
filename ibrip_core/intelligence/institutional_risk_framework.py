# ibrip_core/intelligence/institutional_risk_framework.py

def classify_level(score: int) -> str:
    if score >= 70:
        return "CRITICAL"
    if score >= 50:
        return "ELEVATED"
    if score >= 30:
        return "MODERATE"
    return "LOW"


def execution_risk(snapshot: dict) -> dict:
    score = snapshot["pressure"]["pressure_score"]
    drivers = snapshot["pressure"].get("signals", [])

    return {
        "score": score,
        "level": classify_level(score),
        "drivers": drivers or ["Normal execution behavior"],
    }


def concentration_risk(snapshot: dict) -> dict:
    entity_count = snapshot.get("entity_count", 0)
    iceberg = snapshot.get("iceberg_entities", 0)

    score = 0
    drivers = []

    if entity_count and entity_count < 5:
        score += 30
        drivers.append("High capital concentration across few entities")

    if iceberg > 0:
        score += 30
        drivers.append("Iceberg execution patterns detected")

    return {
        "score": min(score, 100),
        "level": classify_level(score),
        "drivers": drivers or ["No abnormal capital concentration detected"],
    }


def coordination_risk(snapshot: dict) -> dict:
    ec = snapshot.get("entity_consistency", {})
    phase_transition = snapshot.get("phase_transition", {})

    score = 0
    drivers = []

    if ec.get("consistent"):
        score += 40
        drivers.append("Persistent entity coordination detected")

    if phase_transition.get("severity") in ("MEDIUM", "HIGH"):
        score += 20
        drivers.append("Institutional phase transition underway")

    return {
        "score": min(score, 100),
        "level": classify_level(score),
        "drivers": drivers or ["No coordinated activity detected"],
    }


def volatility_risk(snapshot: dict) -> dict:
    momentum = snapshot.get("momentum", {})
    score = 0
    drivers = []

    if abs(momentum.get("pressure_delta", 0)) > 10:
        score += 25
        drivers.append("Rapid change in pressure dynamics")

    if abs(momentum.get("risk_delta", 0)) > 10:
        score += 25
        drivers.append("Rapid change in risk profile")

    return {
        "score": min(score, 100),
        "level": classify_level(score),
        "drivers": drivers or ["Stable volatility conditions"],
    }


def compute_institutional_risk_framework(snapshot: dict) -> dict:
    exec_risk = execution_risk(snapshot)
    conc_risk = concentration_risk(snapshot)
    coord_risk = coordination_risk(snapshot)
    vol_risk = volatility_risk(snapshot)

    composite = int(
        exec_risk["score"] * 0.30 +
        conc_risk["score"] * 0.25 +
        coord_risk["score"] * 0.25 +
        vol_risk["score"] * 0.20
    )

    return {
        "composite_risk_score": composite,
        "risk_level": classify_level(composite),
        "components": {
            "execution_risk": exec_risk,
            "concentration_risk": conc_risk,
            "coordination_risk": coord_risk,
            "volatility_risk": vol_risk,
        },
        "banking_interpretation": (
            "Risk reflects execution speed, entity concentration, "
            "coordination likelihood and volatility spillover potential."
        ),
    }