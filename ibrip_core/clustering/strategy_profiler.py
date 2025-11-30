from typing import Dict


from typing import Dict, Set


def profile_entity_strategy(entities: Dict[int, Set[str]]) -> Dict[int, Dict]:
    """
    Assign a high-level strategy profile to each detected entity.
    """

    profiles = {}

    for entity_id, addresses in entities.items():
        wallet_count = len(addresses)

        # Simple, explainable heuristics (MVP)
        if wallet_count == 1:
            strategy = "SINGLE_ACTOR"
        elif wallet_count < 4:
            strategy = "COORDINATED"
        else:
            strategy = "DISTRIBUTED_ENTITY"

        profiles[entity_id] = {
            "strategy": strategy,
            "wallet_count": wallet_count,
            "addresses": list(addresses),
        }

    return profiles