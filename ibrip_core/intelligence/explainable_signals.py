# explainable_signals.py

from typing import Dict, List

def build_explainable_signals(snapshot: Dict) -> Dict:
    explanations = {
        "pressure_contributors": [],
        "risk_contributors": [],
        "confidence_drivers": [],
    }

    pressure = snapshot["pressure"]
    risk = snapshot["risk"]
    confidence = snapshot.get("institutional_confidence", {})

    explanations["pressure_contributors"].extend(
        pressure.get("signals", [])
    )

    explanations["risk_contributors"].extend(
        risk.get("drivers", [])
    )

    explanations["confidence_drivers"].extend(
        confidence.get("drivers", [])
    )

    return explanations