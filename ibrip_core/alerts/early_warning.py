# ibrip_core/alerts/early_warning.py

from typing import Dict


def evaluate_early_institutional_warning(
    *,
    risk_level: str,
    pressure_level: str,
) -> Dict:
    """
    Detects early institutional pressure before market reaction.
    """

    if risk_level == "LOW" and pressure_level in {"BUILDING", "ELEVATED", "CRITICAL"}:
        return {
            "early_warning": True,
            "message": "Early institutional pressure detected before market reaction",
        }

    return {
        "early_warning": False,
        "message": "No early institutional pressure warning",
    }