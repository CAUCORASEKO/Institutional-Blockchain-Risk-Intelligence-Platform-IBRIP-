# ibrip_core/intelligence/historical_stress_backtest.py

from statistics import mean


def run_historical_stress_backtest(
    snapshots: list,
    windows: list = [30, 90]
) -> dict:

    results = {}

    for window in windows:
        window_snaps = snapshots[-window:]

        stress_days = []
        false_positives = 0
        lead_times = []

        current_streak = 0
        streaks = []

        for snap in window_snaps:
            heatmap = snap.get("institutional_risk_heatmap", {})
            warning = snap.get("early_warning", {})

            stressed = (
                heatmap.get("level") in ["HIGH", "CRITICAL"] or
                warning.get("severity") in ["ELEVATED", "CRITICAL"]
            )

            if stressed:
                current_streak += 1
            else:
                if current_streak > 0:
                    streaks.append(current_streak)

                    if current_streak < 2:
                        false_positives += 1
                    else:
                        lead_times.append(current_streak)

                    current_streak = 0

        # catch last streak
        if current_streak > 0:
            streaks.append(current_streak)

        persistence = (
            "VERY_HIGH" if max(streaks, default=0) >= 5 else
            "HIGH" if max(streaks, default=0) >= 3 else
            "MEDIUM" if max(streaks, default=0) >= 2 else
            "LOW"
        )

        results[f"{window}d"] = {
            "stress_events": len(streaks),
            "false_positives": false_positives,
            "avg_lead_time_days": round(mean(lead_times), 1) if lead_times else 0,
            "signal_persistence": persistence
        }

    # Cross-window validation
    consistency = (
        results["30d"]["signal_persistence"] in ["HIGH", "VERY_HIGH"] and
        results["90d"]["signal_persistence"] in ["HIGH", "VERY_HIGH"]
    )

    results["cross_window_consistency"] = consistency
    results["confidence"] = round(0.7 + (0.2 if consistency else 0), 2)

    return results