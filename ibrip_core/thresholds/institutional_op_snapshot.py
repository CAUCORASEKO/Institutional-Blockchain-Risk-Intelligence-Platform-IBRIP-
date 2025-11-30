from datetime import datetime
from typing import Dict

from ibrip_core.thresholds.institutional_thresholds import (
    evaluate_institutional_threshold
)

def build_institutional_op_snapshot(
    *,
    block: int,
    risk: Dict,
    pressure: Dict,
    institutional_state: Dict,
    iceberg_entities: int,
    entity_count: int,
) -> Dict:

    decision = evaluate_institutional_threshold(
        risk_level=risk["risk_level"],
        pressure_level=pressure["pressure_level"],
    )

    return {
        "timestamp": datetime.utcnow().isoformat(),
        "block": block,

        "risk": risk,
        "pressure": pressure,
        "institutional_state": institutional_state,

        "entity_count": entity_count,
        "iceberg_entities": iceberg_entities,

        # ✅ clave
        "decision": decision,

        # shortcuts para dashboards
        "institutional_presence": institutional_state["institutional_presence"],
        "confidence": institutional_state["confidence"],
    }