# backfill_daily_windows.py

import argparse
from datetime import datetime, timedelta, timezone

from ibrip_core.aggregation.daily_light_window import (
    build_daily_light_window,
)
from ibrip_core.storage.daily_store import persist_daily_snapshot

RPC_URL = "https://eth-mainnet.g.alchemy.com/v2/wHyzj1dLOfO2M66HLDGbR"


def main(days: int):
    print("────────────────────────────────────────────────────")
    print("IBRIP — Institutional Backfill Engine")
    print(f"Backfilling last {days} days (UTC)")
    print("────────────────────────────────────────────────────")
    print()

    today = datetime.now(timezone.utc).replace(
        hour=0, minute=0, second=0, microsecond=0
    )

    for i in range(1, days + 1):
        day = today - timedelta(days=i)
        date_str = day.date().isoformat()

        print(f"⏳ Processing {date_str}...")

        try:
            snapshot = build_daily_light_window(
                rpc_url=RPC_URL,
                day=day,
            )

            persist_daily_snapshot(snapshot)

            # ✅ SAFE ACCESS (light snapshots may not count txs)
            tx_count = snapshot.get("tx_count")

            print(
                f"✅ {date_str} | "
                f"pressure={snapshot['pressure']['pressure_level']} | "
                f"risk={snapshot['risk']['risk_level']} | "
                f"tx={'N/A' if tx_count is None else tx_count}"
            )
            print()

        except Exception as e:
            print(f"⚠️ Failed {date_str} → {e}")
            print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--days",
        type=int,
        default=7,
        help="Number of past days to backfill (UTC)",
    )
    args = parser.parse_args()
    main(days=args.days)