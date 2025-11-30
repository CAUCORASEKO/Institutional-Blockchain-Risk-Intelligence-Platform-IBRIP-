import json
from pathlib import Path
from typing import Dict, List

DATA_DIR = Path("data/daily")


def persist_daily_snapshot(snapshot: Dict) -> None:
    """
    Persists a daily institutional snapshot as JSON.
    One file per UTC date.
    """

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    date = snapshot["date"]
    file_path = DATA_DIR / f"{date}.json"

    with open(file_path, "w") as f:
        json.dump(snapshot, f, indent=2, sort_keys=True)


# =====================================================
# ✅ REQUIRED FOR PASO 10 – HISTORICAL INTELLIGENCE
# =====================================================

def load_recent_daily_snapshots(n: int = 7) -> List[Dict]:
    """
    Loads the last N daily institutional snapshots.
    Used for trend, momentum and acceleration analysis.
    """

    if not DATA_DIR.exists():
        return []

    files = sorted(
        DATA_DIR.glob("*.json"),
        reverse=True
    )

    snapshots: List[Dict] = []

    for file_path in files[:n]:
        try:
            with open(file_path, "r") as f:
                snapshots.append(json.load(f))
        except Exception:
            continue  # Robust to partial/corrupt files

    return list(reversed(snapshots))