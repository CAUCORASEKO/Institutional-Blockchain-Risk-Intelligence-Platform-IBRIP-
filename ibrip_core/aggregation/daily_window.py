from datetime import datetime, timedelta, timezone
from collections import defaultdict
from typing import Dict, List

from ibrip_core.ingestion.node_listener import EthereumNodeListener
from ibrip_core.normalization.tx_normalizer import normalize_transactions
from ibrip_core.clustering.entity_resolution import EntityResolver

from ibrip_core.pattern_detection.iceberg_detector import detect_iceberg_entities
from ibrip_core.risk.risk_score import compute_institutional_risk_score
from ibrip_core.pressure.pressure_score import compute_institutional_pressure_score
from ibrip_core.intelligence.institutional_state import compute_institutional_state

# ✅ PASO 10 imports
from ibrip_core.storage.daily_store import load_recent_daily_snapshots
from ibrip_core.analytics.momentum import compute_pressure_delta
from ibrip_core.analytics.acceleration import compute_pressure_acceleration


def build_daily_institutional_window(
    *,
    rpc_url: str,
    day: datetime | None = None,
) -> Dict:
    """
    Builds a full institutional intelligence snapshot
    for a UTC day (00:00–23:59).
    """

    # ---------- DAY WINDOW ----------
    day = (day or datetime.utcnow()).replace(
        hour=0, minute=0, second=0, microsecond=0, tzinfo=timezone.utc
    )

    start_ts = int(day.timestamp())
    end_ts = int((day + timedelta(days=1)).timestamp())

    listener = EthereumNodeListener(rpc_url)

    # ✅ Assumes block_by_timestamp already implemented
    start_block = listener.block_by_timestamp(start_ts)
    end_block = listener.block_by_timestamp(end_ts)

    # ---------- COLLECT TX ----------
    all_transactions: List[Dict] = []

    for block in range(start_block, end_block + 1):
        raw = listener.fetch_block_transactions(block)
        all_transactions.extend(normalize_transactions(raw))

    # ---------- ENTITY RESOLUTION ----------
    resolver = EntityResolver(all_transactions)
    entities = resolver.resolve_entities()

    # ---------- AGGREGATION ----------
    entity_txs = defaultdict(list)
    entity_volumes = []

    for entity_id, addresses in entities.items():
        total_value = 0

        for tx in all_transactions:
            if tx["from_address"] in addresses or tx["to_address"] in addresses:
                entity_txs[entity_id].append(tx)
                total_value += tx["value"]

        if total_value > 0:
            entity_volumes.append(total_value / 1e18)

    # ---------- PATTERN DETECTION ----------
    icebergs = detect_iceberg_entities(entity_txs)
    iceberg_count = sum(1 for d in icebergs.values() if d["iceberg_likely"])

    avg_volume = (
        sum(entity_volumes) / len(entity_volumes)
        if entity_volumes else 0.0
    )

    # Proxy for execution speed / tempo
    execution_speed_score = min(len(all_transactions) / 5000, 1.0)

    # ---------- CORE SCORES ----------
    risk = compute_institutional_risk_score(
        entity_count=len(entities),
        iceberg_entities=iceberg_count,
        avg_entity_tx_volume_eth=avg_volume,
        execution_speed_score=execution_speed_score,
    )

    pressure = compute_institutional_pressure_score(
        entity_count=len(entities),
        iceberg_entities=iceberg_count,
        avg_entity_tx_volume_eth=avg_volume,
        execution_speed_score=execution_speed_score,
    )

    state = compute_institutional_state(
        risk=risk,
        pressure=pressure,
        iceberg_entities=iceberg_count,
        entity_count=len(entities),
    )

    # ---------- BASE SNAPSHOT ----------
    snapshot = {
        "date": day.date().isoformat(),
        "block_range": {"start": start_block, "end": end_block},
        "tx_count": len(all_transactions),
        "entity_count": len(entities),
        "iceberg_entities": iceberg_count,
        "risk": risk,
        "pressure": pressure,
        "institutional_state": state,
    }

    # ====================================================
    # ✅ PASO 10 — MOMENTUM & ACCELERATION (KEY DIFFERENCE)
    # ====================================================
    history = load_recent_daily_snapshots(n=7)
    extended = history + [snapshot]

    snapshot["momentum"] = {
        "pressure_delta": compute_pressure_delta(extended),
        "pressure_acceleration": compute_pressure_acceleration(extended),
    }

    return snapshot