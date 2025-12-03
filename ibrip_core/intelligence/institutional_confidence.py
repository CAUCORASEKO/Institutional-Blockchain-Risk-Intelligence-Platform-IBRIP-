from typing import Dict


def compute_institutional_confidence(snapshot: Dict) -> Dict:
    """
    Computes an explainable institutional confidence score.
    Bank-grade, deterministic, auditable.
    """

    signals = snapshot.get("institutional_state", {})
    pressure = snapshot.get("pressure", {})
    risk = snapshot.get("risk", {})
    entities = snapshot.get("entity_consistency", {})

    score = 0.0
    drivers = []

    # ---- Entity persistence ----
    if entities.get("consistent"):
        score += 0.3
        drivers.append("Persistent entity behavior detected")

    # ---- Capital pressure ----
    if pressure.get("pressure_level") in ("ELEVATED", "HIGH"):
        score += 0.25
        drivers.append("Elevated capital pressure observed")

    # ---- Risk confirmation ----
    if risk.get("risk_level") in ("ELEVATED", "HIGH"):
        score += 0.2
        drivers.append("Risk metrics confirm non-random behavior")

    # ---- Institutional presence ----
    if signals.get("institutional_presence"):
        score += 0.25
        drivers.append("Institutional presence signals active")

    confidence = min(round(score, 2), 1.0)

    return {
        "institutional_confidence_score": confidence,
        "confidence_level": (
            "LOW" if confidence < 0.4 else
            "MEDIUM" if confidence < 0.7 else
            "HIGH"
        ),
        "drivers": drivers,
        "explainable": True
    }