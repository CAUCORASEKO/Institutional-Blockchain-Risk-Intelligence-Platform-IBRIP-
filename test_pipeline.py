from collections import defaultdict

from ibrip_core.ingestion.node_listener import EthereumNodeListener
from ibrip_core.normalization.tx_normalizer import normalize_transactions
from ibrip_core.clustering.entity_resolution import EntityResolver
from ibrip_core.pattern_detection.iceberg_detector import detect_iceberg_entities

RPC_URL = "https://eth-mainnet.g.alchemy.com/v2/wHyzj1dLOfO2M66HLDGbR"

listener = EthereumNodeListener(RPC_URL)

block = listener.get_latest_block()
raw_txs = listener.fetch_block_transactions(block)

print("Block:", block)
print("Raw txs:", len(raw_txs))

normalized = normalize_transactions(raw_txs)
print("Normalized txs:", len(normalized))

resolver = EntityResolver(normalized)
entities = resolver.resolve_entities()
print("Entities detected:", len(entities))

entity_txs = defaultdict(list)

for entity_id, addresses in entities.items():
    for tx in normalized:
        if tx["from_address"] in addresses or tx["to_address"] in addresses:
            entity_txs[entity_id].append(tx)

icebergs = detect_iceberg_entities(entity_txs)

found = False
for eid, data in icebergs.items():
    if data["iceberg_likely"]:
        print("⚠️ ICEBERG ENTITY DETECTED")
        print(eid, data)
        found = True
        break

if not found:
    print("No iceberg entities detected in this block")