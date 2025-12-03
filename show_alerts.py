# show_alerts.py

from ibrip_core.storage.daily_store import load_recent_daily_snapshots

DAYS = 7


def main():
    history = load_recent_daily_snapshots(n=DAYS)

    if len(history) < 2:
        print("Not enough data to detect institutional transitions.")
        return

    latest = history[-1]
    transition = latest.get("phase_transition", {})
    alert = latest.get("alert", {})

    if transition.get("transition") == "NONE":
        print("────────────────────────────────────────────────────")
        print("IBRIP — Institutional Alert Monitor")
        print("Asset: Ethereum")
        print("Status: No institutional transition detected")
        print("────────────────────────────────────────────────────")
        return

    # 🔔 ALERT VIEW
    print("════════════════════════════════════════════════════")
    print("⚠️  IBRIP — INSTITUTIONAL ALERT")
    print("Asset : Ethereum")
    print("Date  :", latest["date"])
    print("════════════════════════════════════════════════════")

    print("\nTransition Detected:")
    print("• Phase change :", transition["transition"])
    print("• Signal       :", transition["signal"])
    print("• Severity     :", transition["severity"])

    print("\nMarket Context:")
    print("• Pressure     :", latest["pressure"]["pressure_level"])
    print("• Risk         :", latest["risk"]["risk_level"])
    print(
        "• Confidence   :",
        round(latest["institutional_state"]["confidence"], 2),
    )

    print("\nInterpretation:")
    print(transition["message"])

    if alert:
        print("\nRecommended Action:")
        print("• Alert level  :", alert["alert_level"])
        print("• Action       :", alert["recommended_action"])

    print("════════════════════════════════════════════════════")


if __name__ == "__main__":
    main()