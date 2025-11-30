# ibrip_core/reporting/institutional_report.py

from typing import Dict


def generate_institutional_report(snapshot: Dict) -> Dict:
    """
    Full institutional report suitable for risk committees.
    """

    return {
        "block": snapshot["block"],
        "timestamp": snapshot["timestamp"],
        "state": snapshot["institutional_state"],
        "risk": snapshot["risk"],
        "pressure": snapshot["pressure"],
        "alert": snapshot.get("alert"),
        "decision": snapshot.get("decision"),
        "playbook": snapshot.get("playbook"),
    }