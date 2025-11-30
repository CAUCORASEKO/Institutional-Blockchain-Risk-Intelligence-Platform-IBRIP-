"""
IBRIP - Ethereum Node Listener (Phase 1)

Listens to Ethereum blocks and extracts
basic ETH transfer transactions.

Phase 1 scope:
- Ethereum mainnet
- ETH transfers only
- No token decoding
- Time → block resolution (for institutional reporting)
"""

from web3 import Web3
from typing import List, Dict


class EthereumNodeListener:
    def __init__(self, rpc_url: str):
        self.w3 = Web3(Web3.HTTPProvider(rpc_url))
        if not self.w3.is_connected():
            raise ConnectionError("Unable to connect to Ethereum node")

    # ------------------------------
    # Block access
    # ------------------------------
    def get_latest_block(self) -> int:
        return self.w3.eth.block_number

    def fetch_block_transactions(self, block_number: int) -> List[Dict]:
        block = self.w3.eth.get_block(block_number, full_transactions=True)
        transactions = []

        for tx in block.transactions:
            # ETH transfer only (value > 0)
            if tx["value"] and tx["value"] > 0:
                transactions.append({
                    "tx_hash": tx["hash"].hex(),
                    "from_address": tx["from"],
                    "to_address": tx["to"],
                    "value": tx["value"],
                    "block_number": block_number,
                    "timestamp": block.timestamp,
                })

        return transactions

    # ------------------------------
    # Time-based block resolution
    # ------------------------------
    def block_by_timestamp(self, target_timestamp: int, tolerance: int = 300) -> int:
        """
        Find the closest Ethereum block to a given UNIX timestamp.

        :param target_timestamp: UNIX timestamp (seconds)
        :param tolerance: allowed difference in seconds (default ±5 minutes)
        :return: block number
        """

        latest_block = self.w3.eth.block_number
        earliest_block = 0

        while earliest_block <= latest_block:
            mid = (earliest_block + latest_block) // 2
            block = self.w3.eth.get_block(mid)
            block_ts = block["timestamp"]

            if abs(block_ts - target_timestamp) <= tolerance:
                return block["number"]

            if block_ts < target_timestamp:
                earliest_block = mid + 1
            else:
                latest_block = mid - 1

        # Fallback: return closest known block
        return latest_block