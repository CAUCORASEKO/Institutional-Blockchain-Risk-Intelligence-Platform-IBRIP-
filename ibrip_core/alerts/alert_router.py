# ibrip_core/alerts/alert_router.py



from typing import Dict


def route_institutional_alert(snapshot: Dict) -> Dict:
    """
    Routes alerts based on pre-evaluated institutional decision.
    """

    decision = snapshot["decision"]

    return {
        "alert_level": decision["alert_level"],
        "recommended_action": decision["action"],
    }