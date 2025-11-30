# ibrip_core/pressure/pressure_score.py

from typing import Dict


def compute_institutional_pressure_score(
    *,
    entity_count: int,
    iceberg_entities: int,
    avg_entity_tx_volume_eth: float,
    execution_speed_score: float,
) -> Dict:
    """
    Detects institutional pressure before market price reaction.
    """

    score = 0
    signals = []

    # 1. Execution urgency (30)
    speed_component = int(execution_speed_score * 30)
    if speed_component > 10:
        signals.append("Accelerated execution tempo detected")
    score += speed_component

    # 2. Capital conviction (30)
    if avg_entity_tx_volume_eth > 50:
        score += 30
        signals.append("High capital commitment per entity")
    elif avg_entity_tx_volume_eth > 10:
        score += 15
        signals.append("Moderate capital accumulation")

    # 3. Structural preparation (20)
    if entity_count >= 3:
        score += 20
        signals.append("Multi-entity structural formation observed")
    elif entity_count > 0:
        score += 10
        signals.append("Initial entity structuring detected")

    # 4. Discrete execution attempts (20)
    if iceberg_entities > 0:
        score += min(iceberg_entities * 10, 20)
        signals.append("Discrete execution patterns observed")

    return {
        "pressure_score": min(score, 100),
        "pressure_level": pressure_label(score),
        "signals": signals or ["No measurable institutional pressure detected"],
    }


def pressure_label(score: int) -> str:
    if score < 20:
        return "NONE"
    if score < 40:
        return "BUILDING"
    if score < 70:
        return "ELEVATED"
    return "CRITICAL"