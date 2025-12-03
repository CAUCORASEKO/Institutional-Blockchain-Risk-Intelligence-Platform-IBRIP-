# ibrip_core/snapshot/snapshot_builder.py

from datetime import datetime, timezone


def build_institutional_snapshot(
    *,
    raw_snapshot: dict,
    momentum: dict,
    institutional_phase: str,
    phase_transition: dict,
    alert: dict,
    entity_consistency: dict,
    risk_heatmap: dict,
    institutional_confidence: float,
    bank_risk_profiles: dict,
    stress_scenarios: dict,
    early_warning: dict,
    business_impact: dict,
    role_views: dict,
    explainable_signals: dict,
    decision_rationale: dict,
    audit_trail: dict,
) -> dict:
    """
    Canonical BANK-GRADE SNAPSHOT v1.0
    Single source of truth for PDFs, APIs, dashboards.
    """

    now = datetime.now(timezone.utc).isoformat()

    snapshot = {
        # 1️⃣ META
        "meta": {
            "asset": raw_snapshot.get("asset", "UNKNOWN"),
            "date": raw_snapshot["date"],
            "network": raw_snapshot.get("network", "UNKNOWN"),
            "data_quality": {
                "coverage": raw_snapshot.get("coverage", "FULL"),
                "node_source": raw_snapshot.get("node_source"),
                "confidence_score": institutional_confidence,
            },
            "model_version": "IBRIP v1.0",
            "generation_timestamp": now,
        },

        # 2️⃣ MARKET STATE
        "market_state": {
            "transaction_activity": {
                "tx_count": raw_snapshot.get("tx_count"),
                "large_tx_ratio": raw_snapshot.get("large_tx_ratio"),
            },
            "capital_flow": {
                "total_volume": raw_snapshot.get("volume"),
                "capital_concentration": raw_snapshot.get("capital_concentration"),
            },
            "execution_behavior": raw_snapshot.get("execution_behavior"),
        },

        # 3️⃣ INSTITUTIONAL RISK
        "institutional_risk": {
            "phase": institutional_phase,
            "risk_level": raw_snapshot["risk"]["risk_level"],
            "pressure_level": raw_snapshot["pressure"]["pressure_level"],
            "risk_scores": {
                "pressure_score": raw_snapshot["pressure"]["pressure_score"],
                "coordination_score": raw_snapshot["risk"].get("coordination_score"),
                "concentration_score": raw_snapshot["risk"].get("concentration_score"),
            },
            "heatmap": risk_heatmap,
        },

        # 4️⃣ MOMENTUM
        "momentum": momentum,

        # 5️⃣ ENTITY ANALYSIS
        "entity_analysis": {
            "entity_presence": entity_consistency.get("consistent", False),
            "consistency": entity_consistency,
            "behavioral_flags": raw_snapshot.get("behavioral_flags", []),
        },

        # 6️⃣ STRESS & WARNINGS
        "stress_and_warning": {
            "early_warning_signals": early_warning,
            "stress_scenarios": stress_scenarios,
        },

        # 7️⃣ BUSINESS IMPACT
        "business_impact": business_impact,

        # 8️⃣ ROLE VIEWS
        "role_views": role_views,

        # 9️⃣ EXPLAINABILITY
        "explainability": {
            "key_drivers": explainable_signals,
            "decision_rationale": decision_rationale,
            "confidence_breakdown": {
                "institutional_confidence": institutional_confidence,
            },
        },

        # 🔟 AUDIT
        "audit": audit_trail,

        # ALERT (kept explicit)
        "alert": alert,
        "phase_transition": phase_transition,
    }

    return snapshot