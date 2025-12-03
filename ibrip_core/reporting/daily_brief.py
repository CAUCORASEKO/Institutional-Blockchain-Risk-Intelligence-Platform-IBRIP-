# ibrip_core/reporting/daily_brief.py

from typing import Dict


def render_daily_institutional_brief(snapshot: Dict) -> str:
    """
    Renders a bank-grade daily institutional intelligence brief.
    """

    state = snapshot["institutional_state"]
    pressure = snapshot["pressure"]
    risk = snapshot["risk"]
    momentum = snapshot.get("momentum", {})
    consistency = snapshot.get("entity_consistency", {})

    confidence = state["confidence"]

    lines = []

    lines.append("IBRIP — Institutional Blockchain Intelligence")
    lines.append("Asset: Ethereum")
    lines.append(f"Date : {snapshot['date']}")
    lines.append("")

    lines.append(f"Institutional Phase : {snapshot['institutional_phase']}")
    lines.append(f"Pressure Level     : {pressure['pressure_level']}")
    lines.append(f"Risk Level         : {risk['risk_level']}")
    lines.append(f"Momentum           : {momentum.get('momentum', 'N/A')}")
    lines.append(f"Confidence         : {round(confidence, 2)}")
    lines.append("")

    lines.append("Entity Behavior:")
    lines.append(
        f"• Recurrent institutional entities : "
        f"{'YES' if consistency.get('consistent') else 'NO'}"
    )
    lines.append(
        f"• Observation window              : "
        f"{consistency.get('window_days', 0)} days"
    )
    lines.append(
        f"• Consistency signal              : "
        f"{consistency.get('signal', 'N/A')}"
    )
    lines.append("")

    lines.append("Key Signals:")
    if state["signals"]:
        for s in state["signals"]:
            lines.append(f"• {s}")
    else:
        lines.append("• No significant institutional signals detected")

    lines.append("")
    lines.append("Interpretation:")

    interpretation = (
        "On-chain activity shows accelerating execution behavior. "
        "Institutional pressure is forming, but no coordinated "
        "entity clusters are confirmed at this stage."
        if pressure["pressure_level"] in {"BUILDING", "ELEVATED"}
        else
        "No meaningful institutional on-chain behavior detected."
    )

    lines.append(interpretation)
    lines.append("")

    lines.append("Recommended Action:")
    lines.append(
        "Continue monitoring. No immediate risk or trading action required."
        if confidence < 0.7
        else "Escalate monitoring to trading and risk teams."
    )

    return "\n".join(lines)