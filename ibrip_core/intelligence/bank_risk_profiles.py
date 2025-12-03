# ibrip_core/intelligence/bank_risk_profiles.py

def build_bank_risk_profiles(snapshot: dict) -> dict:
    """
    Translates institutional on-chain signals into
    role-specific bank risk interpretations.
    """

    pressure = snapshot["pressure"]["pressure_level"]
    risk = snapshot["risk"]["risk_level"]
    momentum = snapshot["momentum"]["momentum"]
    consistency = snapshot.get("entity_consistency", {})
    heatmap = snapshot.get("institutional_risk_heatmap", {})
    confidence = snapshot.get("institutional_confidence", 0.5)

    profiles = {}

    # --------------------------------------------------
    # 🏦 Risk Management Profile
    # --------------------------------------------------
    profiles["risk_management"] = {
        "severity": (
            "HIGH" if risk in {"ELEVATED", "HIGH"} else
            "MEDIUM" if pressure in {"BUILDING", "ELEVATED"} else
            "LOW"
        ),
        "interpretation": (
            "Elevated institutional activity detected. "
            "Potential for capital concentration and volatility expansion."
            if risk != "LOW"
            else "No abnormal systemic on-chain risk detected."
        ),
        "recommended_action": (
            "Increase monitoring frequency and review exposure limits."
            if risk != "LOW"
            else "Maintain standard monitoring procedures."
        ),
        "confidence": confidence
    }

    # --------------------------------------------------
    # 📈 Trading / Markets Profile
    # --------------------------------------------------
    profiles["trading"] = {
        "severity": (
            "OPPORTUNITY"
            if pressure in {"ELEVATED", "HIGH"} and momentum != "DECLINING"
            else "NEUTRAL"
        ),
        "interpretation": (
            "Institutional positioning signals detected. "
            "Market may be entering accumulation or distribution phase."
            if pressure != "LOW"
            else "No meaningful institutional positioning detected."
        ),
        "recommended_action": (
            "Prepare for directional or volatility strategies."
            if pressure != "LOW"
            else "No tactical action advised."
        ),
        "confidence": confidence
    }

    # --------------------------------------------------
    # 💰 Treasury Profile
    # --------------------------------------------------
    profiles["treasury"] = {
        "severity": (
            "ATTENTION"
            if pressure in {"ELEVATED", "HIGH"} or consistency.get("consistent")
            else "NORMAL"
        ),
        "interpretation": (
            "Large-scale capital movements suggest upcoming liquidity shifts."
            if pressure != "LOW"
            else "Liquidity conditions appear stable."
        ),
        "recommended_action": (
            "Review liquidity buffers and funding posture."
            if pressure != "LOW"
            else "No treasury action required."
        ),
        "confidence": confidence
    }

    # --------------------------------------------------
    # 🛡 Compliance / AML Profile
    # --------------------------------------------------
    profiles["compliance"] = {
        "severity": (
            "REVIEW"
            if consistency.get("consistent") and risk != "LOW"
            else "CLEAR"
        ),
        "interpretation": (
            "Repeated entity behavior may warrant enhanced transaction review."
            if consistency.get("consistent")
            else "No abnormal entity behavior detected."
        ),
        "recommended_action": (
            "Increase scrutiny on large or clustered flows."
            if consistency.get("consistent")
            else "Standard compliance controls sufficient."
        ),
        "confidence": confidence
    }

    return profiles