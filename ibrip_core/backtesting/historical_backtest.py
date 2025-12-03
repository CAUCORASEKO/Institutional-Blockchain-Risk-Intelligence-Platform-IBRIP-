# ibrip_core/backtesting/historical_backtest.py

# ibrip_core/backtesting/historical_backtest.py

from typing import Dict, List
from datetime import datetime

from ibrip_core.storage.daily_store import (
    load_recent_daily_snapshots_by_asset
)

# =====================================================
# HISTORICAL BACKTEST — BANK GRADE v1.0
# =====================================================

RISK_ORDER = ["LOW", "MODERATE", "ELEVATED", "HIGH", "SEVERE"]


def _risk_to_int(level: str) -> int:
    try:
        return RISK_ORDER.index(level)
    except ValueError:
        return 0


def _int_to_risk(value: float) -> str:
    idx = int(round(value))
    idx = max(0, min(idx, len(RISK_ORDER) - 1))
    return RISK_ORDER[idx]


def run_historical_backtest(
    asset: str,
    window_days: int = 90,
) -> Dict:
    """
    BANK-GRADE Historical Backtest

    Replays historical institutional snapshots to evaluate:
    - Phase transition frequency
    - Early warning behavior
    - Risk accumulation & persistence
    - Confidence stability

    This is NOT a trading backtest.
    This is SIGNAL BEHAVIOR & RISK ANALYTICS.
    """

    snapshots: List[Dict] = load_recent_daily_snapshots_by_asset(
        asset=asset,
        n=window_days
    )

    if len(snapshots) < 5:
        return {
            "asset": asset,
            "error": "INSUFFICIENT_DATA",
            "available_days": len(snapshots),
            "minimum_required": 5
        }

    phase_transitions = 0
    early_warnings = 0
    false_positives = 0  # reserved for later classification

    risk_values: List[int] = []
    confidence_values: List[float] = []

    notable_periods = []
    prev_phase = None

    for snap in snapshots:
        # ------------------------------
        # Phase transitions
        # ------------------------------
        phase = snap.get("institutional_phase")
        if prev_phase and phase != prev_phase:
            phase_transitions += 1
        prev_phase = phase

        # ------------------------------
        # Early warning signals
        # ------------------------------
        early = snap.get("early_warning", {})
        if early.get("signal") == "WARNING":
            early_warnings += 1
            notable_periods.append({
                "date": snap["date"],
                "type": "EARLY_WARNING",
                "context": early.get(
                    "message",
                    "Early warning signal detected"
                )
            })

        # ------------------------------
        # Risk behavior
        # ------------------------------
        risk_level = snap.get("risk", {}).get("risk_level", "LOW")
        risk_values.append(_risk_to_int(risk_level))

        # ------------------------------
        # Confidence stability
        # Expected schema:
        # institutional_confidence = { score: float, level: str }
        # ------------------------------
        conf = snap.get("institutional_confidence", {}).get("score")
        if isinstance(conf, (int, float)):
            confidence_values.append(conf)

    # ------------------------------
    # Risk statistics
    # ------------------------------
    avg_risk_value = sum(risk_values) / len(risk_values)
    max_risk_value = max(risk_values)

    days_high_or_above = sum(
        1 for r in risk_values if r >= RISK_ORDER.index("HIGH")
    )

    # ------------------------------
    # Confidence statistics
    # ------------------------------
    if confidence_values:
        avg_conf = sum(confidence_values) / len(confidence_values)
        variance = sum(
            (c - avg_conf) ** 2 for c in confidence_values
        ) / len(confidence_values)
    else:
        avg_conf = None
        variance = None

    return {
        "asset": asset,
        "window_days": len(snapshots),
        "start_date": snapshots[0]["date"],
        "end_date": snapshots[-1]["date"],

        "signal_summary": {
            "phase_transitions": phase_transitions,
            "early_warnings": early_warnings,
            "false_positives": {
                "count": false_positives,
                "status": "NOT_IMPLEMENTED"
            }
        },

        "risk_behavior": {
            "average_risk_level": _int_to_risk(avg_risk_value),
            "max_risk_level": RISK_ORDER[max_risk_value],
            "days_high_or_above": days_high_or_above
        },

        "confidence_stability": {
            "average_confidence": round(avg_conf, 2) if avg_conf is not None else None,
            "variance": round(variance, 3) if variance is not None else None
        },

        "notable_periods": notable_periods[:5],

        "_metadata": {
            "engine": "IBRIP",
            "module": "historical_backtest",
            "version": "1.0",
            "generated_at": datetime.utcnow().isoformat() + "Z"
        }
    }


# =====================================================
# CLI / AD-HOC EXECUTION
# =====================================================

if __name__ == "__main__":
    result = run_historical_backtest(
        asset="ETH",
        window_days=90
    )

    print("\n=== HISTORICAL INSTITUTIONAL BACKTEST ===")
    for k, v in result.items():
        print(f"{k}: {v}")