# ibrip_core/aggregation/daily_light_window.py

from datetime import datetime, timedelta, timezone
from typing import Dict

from ibrip_core.ingestion.node_listener import EthereumNodeListener
from ibrip_core.pressure.pressure_score import compute_institutional_pressure_score
from ibrip_core.risk.risk_score import compute_institutional_risk_score
from ibrip_core.intelligence.institutional_state import compute_institutional_state


def build_daily_light_window(
    *,
    rpc_url: str,
    day: datetime | None = None,
) -> Dict:
    """
    Ultra-fast daily window for historical backfill.
    Uses block density instead of per-block tx scanning.
    """

    day = (day or datetime.utcnow()).replace(
        hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone.utc
    )

    start_ts = int(day.timestamp())
    end_ts = int((day + timedelta(days=1)).timestamp())

    listener = EthereumNodeListener(rpc_url)

    # ✅ Only TWO RPC calls
    start_block = listener.block_by_timestamp(start_ts)
    end_block = listener.block_by_timestamp(end_ts)

    blocks_in_day = end_block - start_block + 1

    # ✅ Proxy: normalized block density
    # ~6500 = neutral, 7500+ = elevated activity
    execution_speed_score = min(blocks_in_day / 7500, 1.0)

    entity_count = 0
    iceberg_entities = 0
    avg_entity_tx_volume_eth = 0.0

    risk = compute_institutional_risk_score(
        entity_count=entity_count,
        iceberg_entities=iceberg_entities,
        avg_entity_tx_volume_eth=avg_entity_tx_volume_eth,
        execution_speed_score=execution_speed_score,
    )

    pressure = compute_institutional_pressure_score(
        entity_count=entity_count,
        iceberg_entities=iceberg_entities,
        avg_entity_tx_volume_eth=avg_entity_tx_volume_eth,
        execution_speed_score=execution_speed_score,
    )

    state = compute_institutional_state(
        risk=risk,
        pressure=pressure,
        iceberg_entities=iceberg_entities,
        entity_count=entity_count,
    )

    return {
        "date": day.date().isoformat(),
        "block_range": {
            "start": start_block,
            "end": end_block,
        },

        # ✅ REQUIRED FOR COMPATIBILITY
        "tx_count": None,



        "blocks_in_day": blocks_in_day,
        "entity_count": entity_count,
        "iceberg_entities": iceberg_entities,
        "risk": risk,
        "pressure": pressure,
        "institutional_state": state,
        "momentum": {
            "momentum": "INSUFFICIENT_DATA",
            "pressure_delta": 0,
            "risk_delta": 0,
            "confidence_delta": 0,
            "signals": [],
        },
        "institutional_phase": "N/A",
        "phase_transition": {
            "transition": "NONE",
            "signal": "STABLE",
            "severity": "NONE",
            "message": "No meaningful institutional transition detected",
        },
    }