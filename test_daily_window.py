# test_daily_window.py

from ibrip_core.aggregation.daily_window import (
    build_daily_institutional_window
)
from ibrip_core.storage.daily_store import (
    persist_daily_snapshot
)

RPC_URL = "https://eth-mainnet.g.alchemy.com/v2/wHyzj1dLOfO2M66HLDGbR"


def main():
    snapshot = build_daily_institutional_window(
        rpc_url=RPC_URL
    )

    print("\n=== DAILY INSTITUTIONAL WINDOW ===")
    for k, v in snapshot.items():
        print(f"{k}: {v}")

    persist_daily_snapshot(snapshot)
    print("\n✅ Daily snapshot persisted")


if __name__ == "__main__":
    main()