import requests
import time
from typing import List, Dict

BLOCKSTREAM_API = "https://blockstream.info/api"
MEMPOOL_API = "https://mempool.space/api"


class BitcoinNodeListener:
    def __init__(self, timeout: int = 10, retries: int = 3):
        self.timeout = timeout
        self.retries = retries

    # ------------------------------
    # Helpers
    # ------------------------------
    def _get(self, url: str) -> requests.Response:
        last_exc = None
        for _ in range(self.retries):
            try:
                r = requests.get(url, timeout=self.timeout)
                r.raise_for_status()
                return r
            except Exception as e:
                last_exc = e
                time.sleep(1)
        raise last_exc

    # ------------------------------
    # Block height
    # ------------------------------
    def get_latest_block_height(self) -> int:
        try:
            r = self._get(f"{BLOCKSTREAM_API}/blocks/tip/height")
            return int(r.text)
        except Exception:
            # fallback
            r = self._get(f"{MEMPOOL_API}/blocks/tip/height")
            return int(r.text)

    # ------------------------------
    # Transactions
    # ------------------------------
    def fetch_block_transactions(self, height: int) -> List[Dict]:
        # Try Blockstream first
        try:
            r = self._get(f"{BLOCKSTREAM_API}/block-height/{height}")
            block_hash = r.text
            r = self._get(f"{BLOCKSTREAM_API}/block/{block_hash}/txs")
            txs = r.json()
        except Exception:
            # fallback to mempool
            r = self._get(f"{MEMPOOL_API}/block-height/{height}")
            block_hash = r.text
            r = self._get(f"{MEMPOOL_API}/block/{block_hash}/txs")
            txs = r.json()

        transactions = []
        for tx in txs:
            total_output = sum(vout["value"] for vout in tx.get("vout", []))
            if total_output > 0:
                transactions.append({
                    "tx_hash": tx["txid"],
                    "value": total_output,  # sats
                    "timestamp": tx.get("status", {}).get("block_time"),
                    "block_height": height,
                })

        return transactions