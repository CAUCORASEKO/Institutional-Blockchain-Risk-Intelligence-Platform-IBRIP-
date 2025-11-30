from typing import List, Dict
from hexbytes import HexBytes


def normalize_transactions(raw_txs: List) -> List[Dict]:
    """
    Normalize raw Web3 transaction objects (AttributeDict or dict)
    into a safe, auditable structure.
    """
    normalized = []

    for tx in raw_txs:
        # tx_hash
        tx_hash = (
            tx.hash.hex()
            if hasattr(tx, "hash") and isinstance(tx.hash, (bytes, HexBytes))
            else str(getattr(tx, "hash", None))
        )

        # from / to
        from_address = getattr(tx, "from_", None) or tx.get("from")
        to_address = getattr(tx, "to", None) or tx.get("to")

        # value & block
        value = int(getattr(tx, "value", tx.get("value", 0)))
        block_number = getattr(tx, "blockNumber", tx.get("blockNumber"))

        normalized.append({
            "tx_hash": tx_hash,
            "from_address": from_address,
            "to_address": to_address,
            "value": value,
            "block_number": block_number,
        })

    return normalized