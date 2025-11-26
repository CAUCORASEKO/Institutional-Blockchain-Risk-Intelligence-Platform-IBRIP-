# IBRIP — Institutional Blockchain Risk Intelligence Platform

**IBRIP** is an internal-first institutional analytics platform designed to analyze blockchain data at the *entity* level rather than at the address level.

The goal of the project is to provide banks and institutional stakeholders with sovereign, auditable, and high-signal on-chain intelligence by combining:
- direct blockchain data access
- relational (graph-based) analysis
- behavioral pattern detection
- predictive signal generation

This repository focuses on the **core analytical engine**, not on SaaS delivery or public-facing applications.

---

## 🎯 Core Principles

- **Institution-first**: Designed as an internal analytical tool, deployable inside controlled environments.
- **Data sovereignty**: Minimize reliance on third-party APIs.
- **Entity-level intelligence**: Monitor economic actors, not individual wallets.
- **Explainability over hype**: Signals must be traceable and auditable.
- **Incremental complexity**: Start simple, scale methodically.

---

## 🧠 System Overview

IBRIP is structured around three conceptual pillars:

### 1. Data Autonomy Layer
- Local blockchain node (light / pruned / archival as required)
- Historical data ingestion from raw datasets (e.g. BigQuery / ETL providers)
- Unified ingestion pipeline

### 2. Relational Intelligence Core
- Address normalization
- Graph-based entity clustering
- Pattern detection (e.g. iceberg behavior, fund aggregation)
- Noise reduction through entity resolution

### 3. Predictive Intelligence Layer (later phase)
- Feature engineering based on entity behavior
- Probability-weighted movement signals
- Correlation with market sentiment and external events

---

## 🏗️ Project Structure (Initial)

```
ibrip-core/
│
├── ingestion/              # Blockchain and historical data ingestion
│   ├── node_listener.py
│   ├── historical_loader.py
│
├── normalization/          # Data cleaning and normalization
│   ├── tx_normalizer.py
│   ├── address_normalizer.py
│
├── storage/                # Database schemas and adapters
│   ├── postgres_schema.sql
│   ├── graph_adapter.py
│
├── clustering/             # Entity resolution & graph analysis
│   ├── entity_resolution.py
│   ├── heuristics.py
│
├── pattern_detection/      # Behavioral pattern detection
│   ├── iceberg_detector.py
│
├── ml/                     # Predictive modeling (future phase)
│   ├── feature_engineering.py
│   ├── movement_classifier.py
│
├── api/                    # Internal API layer
│   ├── fastapi_app.py
│
├── dashboard/              # Internal dashboards (minimal UI)
│   ├── streamlit_app.py
│
└── README.md
```

## 🧪 MVP Scope (Phase 1)

The initial MVP intentionally excludes:
- multi-chain support
- public APIs
- real-time trading signals
- user management
- production-grade UI

**Phase 1 focuses on:**
- ingesting Ethereum transaction data
- storing normalized transaction history
- performing basic entity clustering
- detecting large-volume behavioral patterns
- exposing internal analytical outputs

---

## 🛠️ Technology Stack

- **Language**: Python
- **Blockchain**: Ethereum (initial focus)
- **Database**:
  - PostgreSQL (relational)
  - Graph layer (NetworkX / Neo4j – TBD)
- **API**: FastAPI
- **Dashboard**: Streamlit or Dash
- **ML (later)**: Scikit-learn

---

## 🚧 Development Status

Project initialized.  
Architecture and scope defined.  
Implementation starts with data ingestion and normalization.

---

## ⚠️ Disclaimer

This repository is experimental and research-oriented.
It is **not** a trading tool, not a financial advisory product, and not intended for retail use.

---

## 📌 Next Steps

- Initialize repository structure
- Implement Ethereum data ingestion (last N blocks)
- Design initial database schema
- Build first normalization pipeline

