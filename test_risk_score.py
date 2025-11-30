# test_risk_score.py

from collections import defaultdict

from ibrip_core.ingestion.node_listener import EthereumNodeListener
from ibrip_core.normalization.tx_normalizer import normalize_transactions
from ibrip_core.clustering.entity_resolution import EntityResolver
from ibrip_core.pattern_detection.iceberg_detector import detect_iceberg_entities

from ibrip_core.risk.risk_score import compute_institutional_risk_score
from ibrip_core.pressure.pressure_score import compute_institutional_pressure_score

from ibrip_core.intelligence.institutional_state import compute_institutional_state
from ibrip_core.intelligence.institutional_op_snapshot import (
    build_institutional_op_snapshot
)

from ibrip_core.alerts.alert_router import route_institutional_alert


RPC_URL = "https://eth-mainnet.g.alchemy.com/v2/wHyzj1dLOfO2M66HLDGbR"

# === PIPELINE ===
listener = EthereumNodeListener(RPC_URL)

block = listener.get_latest_block()
raw_txs = listener.fetch_block_transactions(block)
normalized = normalize_transactions(raw_txs)

resolver = EntityResolver(normalized)
entities = resolver.resolve_entities()

# === ENTITY AGGREGATION ===
entity_txs = defaultdict(list)
entity_volumes = []

for entity_id, addresses in entities.items():
    total_value = 0
    for tx in normalized:
        if tx["from_address"] in addresses or tx["to_address"] in addresses:
            entity_txs[entity_id].append(tx)
            total_value += tx["value"]

    if total_value > 0:
        entity_volumes.append(total_value / 1e18)

# === PATTERN DETECTION ===
icebergs = detect_iceberg_entities(entity_txs)
iceberg_count = sum(
    1 for d in icebergs.values() if d["iceberg_likely"]
)

avg_volume = (
    sum(entity_volumes) / len(entity_volumes)
    if entity_volumes else 0.0
)

execution_speed_score = min(len(normalized) / 200, 1.0)

# === CORE SCORES ===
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

# === OPERATIONAL SNAPSHOT (SSOT) ===
op_snapshot = build_institutional_op_snapshot(
    block=block,
    risk=risk,
    pressure=pressure,
    institutional_state=state,
    iceberg_entities=iceberg_count,
    entity_count=len(entities),
)

# === ALERT ROUTING ===
alert = route_institutional_alert(op_snapshot)
op_snapshot["alert"] = alert

# === OUTPUT ===
print("\n=== OPERATIONAL INSTITUTIONAL SNAPSHOT ===")
for k, v in op_snapshot.items():
    print(f"{k}: {v}")

print("\n--- ALERT ROUTING ---")
for k, v in alert.items():
    print(f"{k}: {v}")