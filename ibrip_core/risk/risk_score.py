"""
IBRIP — Institutional Risk Score (IRS)

Produces a single, explainable risk score (0–100)
based on on-chain institutional behavior indicators.
"""

from typing import Dict


def compute_institutional_risk_score(
    *,
    entity_count: int,
    iceberg_entities: int,
    avg_entity_tx_volume_eth: float,
    execution_speed_score: float,
) -> Dict:
    """
    Compute an institutional risk score.

    Parameters
    ----------
    entity_count : number of detected entities
    iceberg_entities : number of iceberg-like entities
    avg_entity_tx_volume_eth : average ETH moved per entity
    execution_speed_score : 0–1 score (higher = faster execution)

    Returns
    -------
    Dict with score and explanation
    """

    score = 0
    drivers = []

    # Entity activity (30)
    if entity_count == 0:
        entity_component = 0
        drivers.append("No systemic entity coordination detected")
    else:
        entity_component = min(entity_count * 10, 30)
        drivers.append("Entity clustering activity detected")

    score += entity_component

    # Iceberg execution (30)
    if iceberg_entities > 0:
        iceberg_component = min(iceberg_entities * 15, 30)
        drivers.append("Possible iceberg execution detected")
    else:
        iceberg_component = 0
        drivers.append("No iceberg-like execution patterns detected")

    score += iceberg_component

    # Capital concentration (20)
    if avg_entity_tx_volume_eth > 50:
        concentration_component = 20
        drivers.append("High capital concentration per entity")
    elif avg_entity_tx_volume_eth > 10:
        concentration_component = 10
        drivers.append("Moderate capital concentration")
    else:
        concentration_component = 0

    score += concentration_component

    # Execution speed (20)
    speed_component = int(execution_speed_score * 20)
    if speed_component > 0:
        drivers.append("Accelerated execution behavior")

    score += speed_component

    return {
        "institutional_risk_score": min(score, 100),
        "risk_level": risk_label(score),
        "drivers": drivers or ["No elevated institutional risk detected"],
    }


def risk_label(score: int) -> str:
    if score < 25:
        return "LOW"
    if score < 50:
        return "MODERATE"
    if score < 75:
        return "ELEVATED"
    return "HIGH"