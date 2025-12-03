# audit_trail.py

from typing import Dict
from datetime import datetime

def build_audit_trail(snapshot: Dict) -> Dict:
    return {
        "timestamp": datetime.utcnow().isoformat(),
        "data_sources": [
            "Ethereum public blockchain",
            "Bitcoin public blockchain"
        ],
        "model_components_used": [
            "institutional_pressure",
            "institutional_risk",
            "entity_consistency",
            "momentum_analysis",
            "stress_scenarios",
            "early_warning_signals"
        ],
        "version": "IBRIP v1.0",
        "assumptions": [
            "Public on-chain data reflects institutional execution behavior",
            "Entity persistence indicates coordination risk"
        ],
    }