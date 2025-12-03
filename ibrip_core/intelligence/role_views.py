

# ibrip_core/intelligence/role_views.py

def build_role_views(snapshot: dict) -> dict:
    """
    Builds role-specific intelligence views for bank stakeholders.
    No new calculations. Governance & filtering layer only.
    """

    risk_view = {
        "institutional_risk_heatmap": snapshot.get("institutional_risk_heatmap"),
        "stress_scenarios": snapshot.get("stress_scenarios"),
        "historical_stress_backtest": snapshot.get("historical_stress_backtest"),
        "institutional_confidence": snapshot.get("institutional_confidence"),
        "commentary": "Focus on systemic risk, persistence, and early instability."
    }

    trading_view = {
        "momentum": snapshot.get("momentum"),
        "institutional_phase": snapshot.get("institutional_phase"),
        "early_warning": snapshot.get("early_warning"),
        "pressure": snapshot.get("pressure"),
        "commentary": "Focus on positioning, pressure dynamics, and phase shifts."
    }

    compliance_view = {
        "entity_consistency": snapshot.get("entity_consistency"),
        "bank_risk_profiles": snapshot.get("bank_risk_profiles"),
        "stress_scenarios": snapshot.get("stress_scenarios"),
        "commentary": "Focus on entity persistence, coordination risk, and anomalies."
    }

    innovation_view = {
        "cross_asset_view": snapshot.get("business_impact"),
        "institutional_phase": snapshot.get("institutional_phase"),
        "confidence": snapshot.get("institutional_confidence"),
        "commentary": "Focus on strategic signals, adoption, and new market structures."
    }

    return {
        "risk": risk_view,
        "trading": trading_view,
        "compliance": compliance_view,
        "innovation": innovation_view,
    }