def build_entity_consistency(history_snapshots, min_days=2):

    registry = {}

    for snap in history_snapshots:
        date = snap["date"]

        for entity_id, stats in snap.get("entity_activity", {}).items():
            if entity_id not in registry:
                registry[entity_id] = {
                    "days": set(),
                    "volumes": []
                }

            registry[entity_id]["days"].add(date)
            registry[entity_id]["volumes"].append(stats["volume_eth"])

    results = []

    for entity_id, data in registry.items():
        days_active = len(data["days"])

        if days_active >= min_days:
            avg_volume = sum(data["volumes"]) / len(data["volumes"])
            consistency = min(days_active / 7, 1.0)

            results.append({
                "entity_id": entity_id,
                "days_active": days_active,
                "avg_daily_volume_eth": round(avg_volume, 2),
                "consistency_score": round(consistency, 2),
                "classification": "PROTO_INSTITUTION"
            })

    return sorted(
        results,
        key=lambda x: (x["days_active"], x["avg_daily_volume_eth"]),
        reverse=True
    )