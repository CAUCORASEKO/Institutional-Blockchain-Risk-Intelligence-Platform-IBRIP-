"""
IBRIP – Iceberg / Stealth Execution Detector (Phase 1)

Detects entities that likely split large capital movements
into many smaller transactions to hide intent.

Rule-based, explainable, bank-auditable.
"""

from collections import defaultdict
from statistics import mean
from typing import Dict, List


def detect_iceberg_entities(
    entity_transactions: Dict[int, List[Dict]],
    min_tx_count: int = 5,
    time_window_blocks: int = 20,
    max_avg_tx_value_eth: float = 5.0,
) -> Dict[int, Dict]:
    """
    Detect iceberg-like execution patterns.

    :param entity_transactions: {entity_id: [normalized txs]}
    :param min_tx_count: minimum tx count to be considered
    :param time_window_blocks: max block span
    :param max_avg_tx_value_eth: small average tx size threshold
    """

    results = {}

    for entity_id, txs in entity_transactions.items():
        if len(txs) < min_tx_count:
            continue

        blocks = [tx["block_number"] for tx in txs if tx.get("block_number") is not None]
        values = [tx["value"] for tx in txs]

        if not blocks or not values:
            continue

        block_span = max(blocks) - min(blocks)
        avg_value_eth = mean(values) / 1e18  # wei → ETH
        total_value_eth = sum(values) / 1e18

        iceberg_likely = (
            block_span <= time_window_blocks
            and avg_value_eth <= max_avg_tx_value_eth
            and total_value_eth >= max_avg_tx_value_eth * min_tx_count
        )

        results[entity_id] = {
            "iceberg_likely": iceberg_likely,
            "tx_count": len(txs),
            "block_span": block_span,
            "avg_tx_eth": round(avg_value_eth, 4),
            "total_eth": round(total_value_eth, 2),
        }

    return results