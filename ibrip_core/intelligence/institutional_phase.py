# ibrip_core/intelligence/institutional_phase.py

from typing import Dict


def classify_institutional_phase(snapshot: Dict) -> str:
    """
    Classifies the current institutional market phase
    based on pressure, momentum and confidence.

    This is COMMERCIAL LOGIC.
    """

    pressure = snapshot["pressure"]["pressure_level"]
    confidence = snapshot.get("confidence") or snapshot["institutional_state"]["confidence"]
    momentum = snapshot.get("momentum", {})

    delta_pressure = momentum.get("delta_pressure", 0)
    acceleration = momentum.get("pressure_acceleration", 0)

    # ---- PHASE CLASSIFICATION ----

    # No institutional activity
    if pressure == "NONE" and confidence < 0.4:
        return "NO_INSTITUTIONAL_ACTIVITY"

    # Early signs
    if pressure == "BUILDING" and delta_pressure > 0:
        return "ACCUMULATION"

    # Strong coordinated behaviour
    if pressure in {"ELEVATED", "HIGH"} and acceleration > 0:
        return "COORDINATED_POSITIONING"

    # Max risk zone
    if pressure == "HIGH" and confidence >= 0.7:
        return "DISTRIBUTION_RISK"

    # Fallback
    return "MONITORING"