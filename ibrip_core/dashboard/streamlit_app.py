import streamlit as st
from collections import defaultdict

from ibrip_core.ingestion.node_listener import EthereumNodeListener
from ibrip_core.normalization.tx_normalizer import normalize_transactions
from ibrip_core.clustering.entity_resolution import EntityResolver
from ibrip_core.pattern_detection.iceberg_detector import detect_iceberg_entities
from ibrip_core.risk.risk_score import compute_institutional_risk_score

RPC_URL = "https://eth-mainnet.g.alchemy.com/v2/wHyzj1dLOfO2M66HLDGbR"

st.set_page_config(page_title="IBRIP – Institutional Risk Monitor", layout="centered")

st.title("🏦 IBRIP — Institutional Blockchain Risk Monitor")
st.caption("Entity-level, sovereign, on-chain risk intelligence")

if st.button("Run Analysis (Latest Block)"):

    with st.spinner("Analyzing Ethereum mainnet..."):

        listener = EthereumNodeListener(RPC_URL)
        block = listener.get_latest_block()
        raw_txs = listener.fetch_block_transactions(block)

        normalized = normalize_transactions(raw_txs)
        resolver = EntityResolver(normalized)
        entities = resolver.resolve_entities()

        entity_txs = defaultdict(list)
        entity_volumes = []

        for entity_id, addresses in entities.items():
            total_value = 0
            for tx in normalized:
                if tx["from_address"] in addresses or tx["to_address"] in addresses:
                    entity_txs[entity_id].append(tx)
                    total_value += tx["value"]

            if total_value > 0:
                entity_volumes.append(total_value / 1e18)

        icebergs = detect_iceberg_entities(entity_txs)
        iceberg_count = sum(1 for d in icebergs.values() if d["iceberg_likely"])

        avg_volume = sum(entity_volumes) / len(entity_volumes) if entity_volumes else 0.0
        execution_speed_score = min(len(normalized) / 200, 1.0)

        risk = compute_institutional_risk_score(
            entity_count=len(entities),
            iceberg_entities=iceberg_count,
            avg_entity_tx_volume_eth=avg_volume,
            execution_speed_score=execution_speed_score,
        )

    st.subheader(f"Analyzed Block: {block}")
    st.metric(
        label="Institutional Risk Score",
        value=f"{risk['institutional_risk_score']} / 100",
        delta=risk["risk_level"],
    )

    st.markdown("### Risk Drivers")
    for d in risk["drivers"]:
        st.write("•", d)

else:
    st.info("Click the button to analyze the latest Ethereum block.")