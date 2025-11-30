# ibrip_core/intelligence/institutional_snapshot.py

from typing import Dict
from datetime import datetime

from ibrip_core.intelligence.institutional_state import compute_institutional_state
from ibrip_core.intelligence.institutional_report import generate_institutional_report
from ibrip_core.alerts.early_warning import evaluate_early_institutional_warning


def generate_institutional_snapshot(
    *,
    block: int,
    risk: Dict,
    pressure: Dict,
) -> Dict:
    """
    Produces a unified institutional intelligence snapshot.
    This represents the full market posture at a given block.
    """

    state = compute_institutional_state(
        risk_level=risk["risk_level"],
        pressure_level=pressure["pressure_level"],
    )

    warning = evaluate_early_institutional_warning(
        risk_level=risk["risk_level"],
        pressure_level=pressure["pressure_level"],
    )

    report = generate_institutional_report(
        block=block,
        risk=risk,
        pressure=pressure,
        state=state,
    )

    return {
        "timestamp": datetime.utcnow().isoformat(),
        "block": block,
        "institutional_state": state,
        "risk": risk,
        "pressure": pressure,
        "early_warning": warning,
        "report": report,
    }