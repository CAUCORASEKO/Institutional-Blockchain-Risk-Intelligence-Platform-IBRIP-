# ibrip_core/intelligence/institutional_report.py

from typing import Dict


def generate_institutional_report(
    *,
    block: int,
    risk: Dict,
    pressure: Dict,
    state: Dict,
) -> Dict:
    """
    Translates institutional signals into a human-readable report
    suitable for banks, funds, and risk committees.
    """

    summary = []

    if state["institutional_presence"]:
        summary.append("Institutional participation detected on-chain.")
    else:
        summary.append("No clear institutional participation detected.")

    if pressure["pressure_level"] in {"ELEVATED", "HIGH"}:
        summary.append("Pre-market positioning pressure may be forming.")
    elif pressure["pressure_level"] == "MODERATE":
        summary.append("Early signs of coordinated positioning observed.")

    if risk["risk_level"] in {"ELEVATED", "HIGH"}:
        summary.append("Elevated institutional risk detected.")
    elif risk["risk_level"] == "MODERATE":
        summary.append("Moderate institutional activity risk.")

    summary.append(
        f"Overall confidence in assessment: {int(state['confidence'] * 100)}%."
    )

    return {
        "block": block,
        "institutional_state": state,
        "risk": risk,
        "pressure": pressure,
        "executive_summary": summary,
    }