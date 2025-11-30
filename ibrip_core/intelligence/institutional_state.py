# ibrip_core/intelligence/institutional_state.py

from typing import Dict, List


def compute_institutional_state(
    *,
    risk: Dict,
    pressure: Dict,
    iceberg_entities: int,
    entity_count: int,
) -> Dict:
    """
    Produces an institutional intelligence snapshot for a block.
    """

    signals: List[str] = []

    if iceberg_entities > 0:
        signals.append("Hidden execution behavior detected")

    if entity_count > 0:
        signals.append("Clustered entity coordination observed")

    if pressure["pressure_level"] in {"ELEVATED", "HIGH"}:
        signals.append("Pre-market institutional pressure forming")

    state = {
        "institutional_presence": entity_count > 0,
        "institutional_pressure": pressure["pressure_level"],
        "institutional_risk": risk["risk_level"],
        "confidence": min(
            0.3
            + (0.2 if iceberg_entities > 0 else 0)
            + (0.2 if entity_count > 1 else 0)
            + (0.3 if pressure["pressure_level"] != "NONE" else 0),
            1.0,
        ),
        "signals": signals or ["No detectable institutional behavior"],
    }

    return state