# decision_rationale.py

from typing import Dict

def build_decision_rationale(snapshot: Dict) -> Dict:
    return {
        "institutional_phase": {
            "value": snapshot["institutional_phase"],
            "justification": (
                "Phase assigned based on pressure level, "
                "risk classification, and absence of sustained coordination"
            ),
        },
        "alert": {
            "level": snapshot["alert"]["alert_level"],
            "justification": snapshot["alert"]["message"],
        },
        "recommended_action": snapshot["alert"]["recommended_action"],
    }