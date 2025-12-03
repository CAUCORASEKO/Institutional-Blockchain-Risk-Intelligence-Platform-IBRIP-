# scripts/export_daily_brief.py

from pathlib import Path
from datetime import datetime

from ibrip_core.storage.daily_store import load_recent_daily_snapshots
from ibrip_core.reporting.daily_brief import render_daily_institutional_brief


OUTPUT_DIR = Path("reports/daily")


def main():
    history = load_recent_daily_snapshots(n=1)

    if not history:
        print("No daily snapshot found.")
        return

    snapshot = history[-1]

    brief = render_daily_institutional_brief(snapshot)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    filename = f"IBRIP_Daily_Brief_{snapshot['date']}.txt"
    path = OUTPUT_DIR / filename

    with open(path, "w") as f:
        f.write(brief)

    print("✅ Daily institutional brief generated")
    print(f"📄 {path}")
    print()
    print("────────────────────────────────────────")
    print(brief)
    print("────────────────────────────────────────")


if __name__ == "__main__":
    main()