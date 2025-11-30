# ibrip_core/decision/institutional_playbook.py

from typing import Dict


def generate_institutional_playbook(
    *,
    decision: Dict,
    institutional_state: Dict,
    alert: Dict,
    regime_confirmation: Dict,
) -> Dict:
    """
    Generates an institutional action playbook based on current intelligence.
    """

    playbook = {
        "current_decision": decision["decision"],
        "urgency": decision["urgency"],
        "human_escalation_required": False,
    }

    # Escalation logic
    if alert["alert_level"] in {"HIGH", "CRITICAL"}:
        playbook["next_if_alert_escalates"] = "IMMEDIATE_RISK_COMMITTEE_REVIEW"
        playbook["human_escalation_required"] = True
    else:
        playbook["next_if_alert_escalates"] = "INCREASE_MONITORING_FREQUENCY"

    if institutional_state["institutional_pressure"] in {"ELEVATED", "HIGH"}:
        playbook["next_if_pressure_increases"] = "EXECUTE_HEDGE_STRATEGY"
    else:
        playbook["next_if_pressure_increases"] = "PREPARE_HEDGE_INFRASTRUCTURE"

    if not regime_confirmation.get("confirmed"):
        playbook["next_if_regime_dissolves"] = "STAND_DOWN_ACTIONS"
    else:
        playbook["next_if_regime_dissolves"] = "GRADUAL_DEESCALATION"

    return playbook