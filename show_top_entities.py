# show_top_entities.py

from ibrip_core.storage.daily_store import load_recent_daily_snapshots

TOP_N = 10


def main():
    history = load_recent_daily_snapshots(n=1)

    if not history:
        print("No daily data available.")
        return

    snapshot = history[-1]
    date = snapshot["date"]
    entities = snapshot.get("entity_ranking", [])

    print("────────────────────────────────────────────────────")
    print("IBRIP — Top Institutional Entities (on-chain)")
    print("Asset : Ethereum")
    print("Date  :", date)
    print("────────────────────────────────────────────────────\n")

    if not entities:
        print("No ranked institutional entities detected.")
        print("────────────────────────────────────────────────────")
        return

    print(f"{'RANK':<5} {'ENTITY':<20} {'TX':<6} {'VOLUME (ETH)':<14} {'AVG TX'}")
    print("-" * 65)

    for idx, e in enumerate(entities[:TOP_N], start=1):
        print(
            f"{idx:<5} "
            f"{e['entity_id'][:18]:<20} "
            f"{e['tx_count']:<6} "
            f"{round(e['total_volume_eth'], 2):<14} "
            f"{round(e['avg_tx_size_eth'], 2)}"
        )

    print("\nInterpretation:")
    print(
        "• Displays the most active clustered entities on-chain\n"
        "• Based on entity-adjusted aggregation\n"
        "• Useful for institutional flow attribution"
    )

    print("────────────────────────────────────────────────────")


if __name__ == "__main__":
    main()