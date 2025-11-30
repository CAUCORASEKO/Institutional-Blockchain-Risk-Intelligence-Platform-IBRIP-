# ibrip_core/intelligence/regime_confirmation.py

from typing import List, Dict


def confirm_institutional_regime(
    *,
    regime_history: List[Dict],
    min_duration: int = 3,
) -> Dict:
    """
    Confirms persistent institutional regimes.
    """

    if len(regime_history) < min_duration:
        return {
            "confirmed": False,
            "regime": "UNCONFIRMED",
            "reason": "Insufficient history",
        }

    last_regimes = [r["regime"] for r in regime_history[-min_duration:]]

    primary = last_regimes[0]

    if not all(r == primary for r in last_regimes):
        return {
            "confirmed": False,
            "regime": primary,
            "reason": "Regime not persistent",
        }

    if primary == "NON_INSTITUTIONAL":
        return {
            "confirmed": False,
            "regime": primary,
            "reason": "No institutional regime present",
        }

    return {
        "confirmed": True,
        "regime": primary,
        "reason": f"Persistent for {min_duration} consecutive blocks",
    }