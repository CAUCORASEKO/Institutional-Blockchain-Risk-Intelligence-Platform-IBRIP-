
from datetime import datetime, timezone

# ============================
# Explainability & Audit (F)
# ============================
from ibrip_core.intelligence.explainable_signals import build_explainable_signals
from ibrip_core.intelligence.decision_rationale import build_decision_rationale
from ibrip_core.intelligence.audit_trail import build_audit_trail

# ============================
# Bank Intelligence Layers
# ============================
from ibrip_core.intelligence.bank_risk_profiles import build_bank_risk_profiles
from ibrip_core.intelligence.role_views import build_role_views

# ============================
# Risk Intelligence (A,B,C)
# ============================
from ibrip_core.intelligence.institutional_risk_heatmap import (
    build_institutional_risk_heatmap
)
from ibrip_core.intelligence.institutional_stress import (
    build_institutional_stress_scenarios
)
from ibrip_core.intelligence.early_warning_signals import (
    build_early_warning_signals
)
from ibrip_core.intelligence.business_impact import map_business_impact

# ============================
# Core Institutional Logic
# ============================
from ibrip_core.aggregation.daily_window import build_daily_institutional_window
from ibrip_core.intelligence.institutional_momentum import (
    compute_institutional_momentum
)
from ibrip_core.intelligence.institutional_phase import (
    classify_institutional_phase
)
from ibrip_core.intelligence.institutional_phase_transition import (
    detect_phase_transition
)
from ibrip_core.intelligence.entity_consistency import build_entity_consistency
from ibrip_core.intelligence.institutional_confidence import (
    compute_institutional_confidence
)

# ============================
# Snapshot Builder (v1.0)
# ============================
from ibrip_core.snapshot.snapshot_builder import build_institutional_snapshot

# ============================
# Alerts & Storage
# ============================
from ibrip_core.alerts.phase_transition_alerts import (
    route_phase_transition_alert
)
from ibrip_core.storage.daily_store import (
    persist_daily_snapshot,
    load_recent_daily_snapshots
)

# ============================
# Config
# ============================
RPC_URL = "https://eth-mainnet.g.alchemy.com/v2/wHyzj1dLOfO2M66HLDGbR"


def main():
    # =====================================================
    # 1️⃣ Build ON-CHAIN Ground Truth
    # =====================================================
    raw_snapshot = build_daily_institutional_window(
        rpc_url=RPC_URL
    )

    # =====================================================
    # 2️⃣ Load History
    # =====================================================
    history = load_recent_daily_snapshots(n=7)
    previous_snapshot = history[-1] if history else None
    history_with_today = history + [raw_snapshot]

    # =====================================================
    # 3️⃣ Enrichment Layer
    # =====================================================
    raw_snapshot["momentum"] = compute_institutional_momentum(
        history_with_today
    )

    raw_snapshot["institutional_phase"] = classify_institutional_phase(
        raw_snapshot
    )

    raw_snapshot["phase_transition"] = detect_phase_transition(
        previous_snapshot=previous_snapshot,
        current_snapshot=raw_snapshot,
    )

    raw_snapshot["alert"] = route_phase_transition_alert(
        raw_snapshot["phase_transition"]
    )

    raw_snapshot["entity_consistency"] = build_entity_consistency(
        history_snapshots=history_with_today,
        min_days=2,
    )

    raw_snapshot["institutional_risk_heatmap"] = (
        build_institutional_risk_heatmap(raw_snapshot)
    )

    raw_snapshot["institutional_confidence"] = (
        compute_institutional_confidence(raw_snapshot)
    )

    raw_snapshot["bank_risk_profiles"] = build_bank_risk_profiles(raw_snapshot)

    raw_snapshot["stress_scenarios"] = (
        build_institutional_stress_scenarios(raw_snapshot)
    )

    raw_snapshot["early_warning"] = build_early_warning_signals(raw_snapshot)
    raw_snapshot["business_impact"] = map_business_impact(raw_snapshot)
    raw_snapshot["role_views"] = build_role_views(raw_snapshot)

    raw_snapshot["explainable_signals"] = build_explainable_signals(raw_snapshot)
    raw_snapshot["decision_rationale"] = build_decision_rationale(raw_snapshot)
    raw_snapshot["audit_trail"] = build_audit_trail(raw_snapshot)

    # =====================================================
    # ✅ Build FINAL BANK-GRADE SNAPSHOT v1.0
    # =====================================================
    final_snapshot = build_institutional_snapshot(
        raw_snapshot=raw_snapshot,
        momentum=raw_snapshot["momentum"],
        institutional_phase=raw_snapshot["institutional_phase"],
        phase_transition=raw_snapshot["phase_transition"],
        alert=raw_snapshot["alert"],
        entity_consistency=raw_snapshot["entity_consistency"],
        risk_heatmap=raw_snapshot["institutional_risk_heatmap"],
        institutional_confidence=raw_snapshot["institutional_confidence"],
        bank_risk_profiles=raw_snapshot["bank_risk_profiles"],
        stress_scenarios=raw_snapshot["stress_scenarios"],
        early_warning=raw_snapshot["early_warning"],
        business_impact=raw_snapshot["business_impact"],
        role_views=raw_snapshot["role_views"],
        explainable_signals=raw_snapshot["explainable_signals"],
        decision_rationale=raw_snapshot["decision_rationale"],
        audit_trail=raw_snapshot["audit_trail"],
    )

    # =====================================================
    # ✅ SINGLE SOURCE OF TRUTH (Persist ONLY this)
    # =====================================================
    persist_daily_snapshot(final_snapshot)

    print("\n✅ Daily snapshot persisted (BANK-GRADE SCHEMA v1.0)")


if __name__ == "__main__":
    main()