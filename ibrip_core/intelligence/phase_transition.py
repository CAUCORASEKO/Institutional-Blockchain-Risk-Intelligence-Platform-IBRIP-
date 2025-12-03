# ibrip_core/intelligence/phase_transition.py

from typing import Dict


def detect_phase_transition(
    *,
    previous: Dict,
    current: Dict,
) -> Dict:
    """
    Detects institutional phase transitions and pressure dynamics
    between two daily snapshots.
    """

    signals = []

    prev_phase = previous.get("institutional_phase")
    curr_phase = current.get("institutional_phase")

    prev_pressure = previous["pressure"]["pressure_level"]
    curr_pressure = current["pressure"]["pressure_level"]

    prev_conf = previous["institutional_state"]["confidence"]
    curr_conf = current["institutional_state"]["confidence"]

    # --- Phase transition ---
    phase_transition = None
    if prev_phase != curr_phase:
        phase_transition = f"{prev_phase} → {curr_phase}"
        signals.append(f"Institutional phase transition: {phase_transition}")

    # --- Pressure trend ---
    if prev_pressure != curr_pressure:
        signals.append(
            f"Pressure level changed: {prev_pressure} → {curr_pressure}"
        )

    # --- Confidence acceleration ---
    confidence_delta = round(curr_conf - prev_conf, 2)
    if confidence_delta >= 0.1:
        signals.append("Confidence accelerating")
    elif confidence_delta <= -0.1:
        signals.append("Confidence declining")

    # --- Early institutional signal ---
    early_signal = (
        curr_pressure in {"BUILDING", "COORDINATED"}
        and confidence_delta > 0
    )

    return {
        "phase_transition": phase_transition,
        "pressure_trend": f"{prev_pressure} → {curr_pressure}",
        "confidence_delta": confidence_delta,
        "early_institutional_signal": early_signal,
        "signals": signals,
    }