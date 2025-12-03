# ibrip_core/intelligence/institutional_phase_transition.py

from typing import Dict


def detect_phase_transition(
    *,
    previous_snapshot: Dict | None,
    current_snapshot: Dict,
) -> Dict:
    """
    Detects institutional phase transitions and acceleration signals
    between consecutive daily snapshots.
    """

    if previous_snapshot is None:
        return {
            "transition": "NONE",
            "signal": "INSUFFICIENT_HISTORY",
            "severity": "NONE",
            "message": "No previous snapshot available for comparison",
        }

    prev_phase = previous_snapshot.get("institutional_phase")
    curr_phase = current_snapshot.get("institutional_phase")

    prev_pressure = previous_snapshot["pressure"]["pressure_level"]
    curr_pressure = current_snapshot["pressure"]["pressure_level"]

    prev_conf = previous_snapshot["institutional_state"]["confidence"]
    curr_conf = current_snapshot["institutional_state"]["confidence"]

    # ----- PHASE CHANGE -----
    if prev_phase != curr_phase:
        if prev_phase == "MONITORING" and curr_phase == "BUILDING":
            return {
                "transition": "MONITORING_TO_BUILDING",
                "signal": "EARLY_ACCUMULATION",
                "severity": "MEDIUM",
                "message": "Institutional activity is starting to form",
            }

        if prev_phase == "BUILDING" and curr_phase == "COORDINATED":
            return {
                "transition": "BUILDING_TO_COORDINATED",
                "signal": "COORDINATED_INSTITUTIONAL_ACTION",
                "severity": "HIGH",
                "message": "Strong coordinated institutional behavior detected",
            }

        if curr_phase == "DISTRIBUTION":
            return {
                "transition": f"{prev_phase}_TO_DISTRIBUTION",
                "signal": "INSTITUTIONAL_EXITING",
                "severity": "HIGH",
                "message": "Institutional distribution phase detected",
            }

    # ----- ACCELERATION WITHOUT PHASE CHANGE -----
    pressure_escalation = (
        prev_pressure != curr_pressure
        and curr_pressure in {"BUILDING", "COORDINATED"}
    )

    confidence_jump = curr_conf - prev_conf >= 0.15

    if pressure_escalation or confidence_jump:
        return {
            "transition": "ACCELERATION",
            "signal": "INSTITUTIONAL_PRESSURE_ACCELERATING",
            "severity": "MEDIUM",
            "message": "Institutional pressure accelerating within same phase",
        }

    # ----- NO TRANSITION -----
    return {
        "transition": "NONE",
        "signal": "STABLE",
        "severity": "NONE",
        "message": "No meaningful institutional transition detected",
    }