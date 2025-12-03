from datetime import datetime, timezone
from typing import Dict

from ibrip_core.ingestion.bitcoin_node_listener import BitcoinNodeListener
from ibrip_core.risk.risk_score import compute_institutional_risk_score
from ibrip_core.pressure.pressure_score import compute_institutional_pressure_score
from ibrip_core.intelligence.institutional_state import compute_institutional_state


def build_daily_btc_institutional_window(
    *,
    blocks_back: int = 12,
    min_btc_threshold: float = 100.0,
) -> Dict:
    """
    Lightweight BTC institutional window.
    Designed for public APIs & fast execution.
    """

    listener = BitcoinNodeListener()
    latest_block = listener.get_latest_block_height()
    start_block = latest_block - blocks_back

    tx_count = 0
    large_tx_count = 0
    total_volume_btc = 0.0

    for height in range(start_block, latest_block + 1):
        txs = listener.fetch_block_transactions(height)

        for tx in txs:
            value_btc = tx["value"] / 1e8
            tx_count += 1
            total_volume_btc += value_btc

            if value_btc >= min_btc_threshold:
                large_tx_count += 1

    execution_speed_score = min(tx_count / 5000, 1.0)

    risk = compute_institutional_risk_score(
        entity_count=large_tx_count,
        iceberg_entities=0,
        avg_entity_tx_volume_eth=total_volume_btc / max(large_tx_count, 1),
        execution_speed_score=execution_speed_score,
    )

    pressure = compute_institutional_pressure_score(
        entity_count=large_tx_count,
        iceberg_entities=0,
        avg_entity_tx_volume_eth=total_volume_btc / max(large_tx_count, 1),
        execution_speed_score=execution_speed_score,
    )

    state = compute_institutional_state(
        risk=risk,
        pressure=pressure,
        iceberg_entities=0,
        entity_count=large_tx_count,
    )

    return {
        "asset": "BTC",
        "date": datetime.now(timezone.utc).date().isoformat(),
        "block_range": {
            "start": start_block,
            "end": latest_block,
        },
        "tx_count": tx_count,
        "large_tx_count": large_tx_count,
        "volume_btc": round(total_volume_btc, 2),
        "risk": risk,
        "pressure": pressure,
        "institutional_state": state,
    }