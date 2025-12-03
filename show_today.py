# show_today.py

from datetime import date
from ibrip_core.storage.daily_store import load_recent_daily_snapshots

ASSET = "Ethereum"


def main():
    snapshots = load_recent_daily_snapshots(n=1)

    if not snapshots:
        print("No daily snapshot found.")
        return

    snap = snapshots[0]

    state = snap["institutional_state"]
    pressure = snap["pressure"]
    risk = snap["risk"]
    momentum = snap.get("momentum", {})
    consistency = snap.get("entity_consistency", {})

    print("────────────────────────────────────────────────────")
    print("IBRIP — Institutional Blockchain Intelligence")
    print("Asset:", ASSET)
    print("Date :", snap["date"])
    print("────────────────────────────────────────────────────")
    print()

    print(f"Pressure            : {pressure['pressure_level']}")
    print(f"Risk                : {risk['risk_level']}")
    print(f"Institutional Phase : {snap['institutional_phase']}")
    print(f"Momentum            : {momentum.get('momentum', 'N/A')}")
    print(f"Confidence          : {round(state['confidence'], 2)}")
    print()

    print("Entity Behavior:")
    print(f" • Consistent entities detected : {'YES' if consistency.get('consistent') else 'NO'}")
    print(f" • Observation window           : {consistency.get('window_days', 'N/A')} days")
    print(f" • Consistency signal           : {consistency.get('signal', 'N/A')}")
    print()

    print("Signals:")
    for s in state["signals"]:
        print(" •", s)

    print()
    print("Interpretation:")
    print("Execution tempo is accelerating on-chain.")
    print("Institutional pressure is forming,")
    print("but coordinated entities are not yet confirmed.")
    print("────────────────────────────────────────────────────")


if __name__ == "__main__":
    main()