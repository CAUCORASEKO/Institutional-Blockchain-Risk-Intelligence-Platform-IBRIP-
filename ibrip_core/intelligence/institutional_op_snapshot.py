# ibrip_core/intelligence/institutional_op_snapshot.py

from typing import Dict
from datetime import datetime


def build_institutional_op_snapshot(
    *,
    block: int,
    risk: Dict,
    pressure: Dict,
    institutional_state: Dict,
    iceberg_entities: int,
    entity_count: int,
) -> Dict:
    """
    Produces an operational-grade institutional snapshot.
    This is the main artifact consumed by dashboards, alerts, or storage.
    """

    return {
        "timestamp": datetime.utcnow().isoformat(),
        "block": block,

        # Core intelligence layers
        "institutional_state": institutional_state,
        "risk": risk,
        "pressure": pressure,

        # Contextual metrics
        "entity_count": entity_count,
        "iceberg_entities": iceberg_entities,

        # Derived flags
        "institutional_presence": institutional_state["institutional_presence"],
        "confidence": institutional_state["confidence"],
    }