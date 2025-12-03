# show_trend.py

from ibrip_core.storage.daily_store import load_recent_daily_snapshots

DAYS = 7
ASSET = "Ethereum"


def main():
    history = load_recent_daily_snapshots(n=DAYS)

    if not history:
        print("No historical data available.")
        return

    print("────────────────────────────────────────────────────")
    print("IBRIP — Institutional Blockchain Intelligence")
    print("Asset :", ASSET)
    print("Window: Last", len(history), "days")
    print("────────────────────────────────────────────────────")
    print()

    print(f"{'DATE':<12} {'PRESSURE':<10} {'PHASE':<15} {'CONF':<5} {'CONS'}")
    print("-" * 65)

    for snap in history:
        date = snap["date"]
        pressure = snap["pressure"]["pressure_level"]
        phase = snap.get("institutional_phase", "N/A")
        confidence = snap["institutional_state"]["confidence"]
        consistent = snap.get("entity_consistency", {}).get("consistent", False)

        print(
            f"{date:<12} "
            f"{pressure:<10} "
            f"{phase:<15} "
            f"{round(confidence,2):<5} "
            f"{'YES' if consistent else 'NO'}"
        )

    latest = history[-1]

    print()
    print("Interpretation:")
    print("• Pressure trend:", latest["pressure"]["pressure_level"])
    print("• Institutional phase:", latest["institutional_phase"])
    print("• Entity consistency:", latest.get("entity_consistency", {}).get("signal"))
    print("────────────────────────────────────────────────────")


if __name__ == "__main__":
    main()