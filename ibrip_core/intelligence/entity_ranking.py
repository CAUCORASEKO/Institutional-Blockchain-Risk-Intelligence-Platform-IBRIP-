from typing import Dict, List


def build_daily_entity_ranking(
    *,
    entity_txs: Dict[str, List[Dict]],
    iceberg_entities: Dict,
) -> List[Dict]:
    """
    Builds a ranked list of institutional entities for a single day.
    """

    ranking = []

    for entity_id, txs in entity_txs.items():
        total_value = sum(tx["value"] for tx in txs) / 1e18
        tx_count = len(txs)

        if tx_count == 0 or total_value <= 0:
            continue

        avg_tx = total_value / tx_count
        active_blocks = len({tx["block_number"] for tx in txs})

        consistency = min(active_blocks / 200, 1.0)

        ranking.append({
            "entity_id": entity_id,
            "tx_count": tx_count,
            "total_volume_eth": round(total_value, 2),
            "average_tx_eth": round(avg_tx, 2),
            "active_blocks": active_blocks,
            "iceberg_likely": iceberg_entities.get(entity_id, {}).get(
                "iceberg_likely", False
            ),
            "consistency_score": round(consistency, 2),
        })

    ranking.sort(
        key=lambda x: (x["total_volume_eth"], x["consistency_score"]),
        reverse=True,
    )

    return ranking