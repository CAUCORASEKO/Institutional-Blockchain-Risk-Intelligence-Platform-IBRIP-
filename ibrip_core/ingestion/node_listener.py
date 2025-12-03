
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

import time
from typing import List, Dict
from web3 import Web3


class EthereumNodeListener:
    def __init__(self, rpc_url: str, retries: int = 3, timeout: int = 10):
        """
        :param rpc_url: Ethereum RPC endpoint
        :param retries: number of connection retries
        :param timeout: request timeout in seconds
        """

        self.w3 = Web3(
            Web3.HTTPProvider(
                rpc_url,
                request_kwargs={"timeout": timeout},
            )
        )

        for attempt in range(retries):
            if self.w3.is_connected():
                return
            time.sleep(1 + attempt)

        raise ConnectionError("Unable to connect to Ethereum node")

    # ------------------------------
    # Block access
    # ------------------------------
    def get_latest_block(self) -> int:
        return self.w3.eth.block_number

    def fetch_block_transactions(self, block_number: int) -> List[Dict]:
        """
        Fetch ETH transfer transactions for a specific block.
        """

        block = self.w3.eth.get_block(block_number, full_transactions=True)
        transactions: List[Dict] = []

        for tx in block.transactions:
            if tx["value"] and tx["value"] > 0:
                transactions.append(
                    {
                        "tx_hash": tx["hash"].hex(),
                        "from_address": tx["from"],
                        "to_address": tx["to"],
                        "value": tx["value"],
                        "block_number": block_number,
                        "timestamp": block.timestamp,
                    }
                )

        return transactions

    # ------------------------------
    # Time-based block resolution
    # ------------------------------
    def block_by_timestamp(self, target_timestamp: int, tolerance: int = 300) -> int:
        """
        Find the closest Ethereum block to a given UNIX timestamp.

        Uses binary search between genesis and latest block.

        :param target_timestamp: UNIX timestamp (seconds)
        :param tolerance: allowed difference in seconds (default ±5 minutes)
        :return: closest block number
        """

        latest_block = self.w3.eth.block_number
        low, high = 0, latest_block

        closest_block = latest_block
        smallest_diff = float("inf")

        while low <= high:
            mid = (low + high) // 2
            block = self.w3.eth.get_block(mid)
            block_ts = block["timestamp"]

            diff = abs(block_ts - target_timestamp)
            if diff < smallest_diff:
                smallest_diff = diff
                closest_block = block["number"]

            if diff <= tolerance:
                return block["number"]

            if block_ts < target_timestamp:
                low = mid + 1
            else:
                high = mid - 1

        # Fallback: closest known block
        return closest_block