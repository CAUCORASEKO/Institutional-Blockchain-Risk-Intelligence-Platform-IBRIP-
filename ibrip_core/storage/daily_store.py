
# daily_store.py

import json
from pathlib import Path
from typing import Dict, List

DATA_DIR = Path("data/daily")


# =====================================================
# PERSISTENCE
# =====================================================

def persist_daily_snapshot(snapshot: Dict) -> None:
    """
    Persists a daily institutional snapshot as JSON.

    Naming convention:
    - ETH_2025-12-01.json
    - BTC_2025-12-01.json

    Backward compatible:
    - If asset is missing, defaults to ETH
    """

    DATA_DIR.mkdir(parents=True, exist_ok=True)

    date = snapshot["date"]
    asset = snapshot.get("asset", "ETH")  # ✅ default ETH (backward compat)

    file_path = DATA_DIR / f"{asset}_{date}.json"

    with open(file_path, "w") as f:
        json.dump(snapshot, f, indent=2, sort_keys=True)


# =====================================================
# HISTORICAL LOADERS
# =====================================================

def load_recent_daily_snapshots(n: int = 7) -> List[Dict]:
    """
    Loads the last N daily snapshots (ANY asset).
    Used for generic dashboards or legacy logic.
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
            continue  # robust to partial/corrupt files

    return list(reversed(snapshots))


def load_recent_daily_snapshots_by_asset(
    asset: str,
    n: int = 7
) -> List[Dict]:
    """
    Loads the last N daily snapshots for a specific asset.

    REQUIRED for:
    - ETH + BTC unified PDFs
    - Asset-specific trends
    - Bank dashboards
    """

    if not DATA_DIR.exists():
        return []

    files = sorted(
        DATA_DIR.glob(f"{asset}_*.json")
    )

    snapshots: List[Dict] = []

    for file_path in files[-n:]:
        try:
            with open(file_path, "r") as f:
                snapshots.append(json.load(f))
        except Exception:
            continue

    return snapshots