-- ============================================
-- IBRIP – Initial PostgreSQL Schema
-- Phase 1: Core Blockchain Data Storage
-- ============================================

-- ---------
-- Blocks
-- ---------
CREATE TABLE IF NOT EXISTS blocks (
    block_number      BIGINT PRIMARY KEY,
    block_hash        VARCHAR(66) UNIQUE NOT NULL,
    timestamp         TIMESTAMP NOT NULL
);

-- -------------
-- Addresses
-- -------------
CREATE TABLE IF NOT EXISTS addresses (
    id                SERIAL PRIMARY KEY,
    address            VARCHAR(42) UNIQUE NOT NULL
);

-- ----------------
-- Transactions
-- ----------------
CREATE TABLE IF NOT EXISTS transactions (
    tx_hash            VARCHAR(66) PRIMARY KEY,
    block_number       BIGINT REFERENCES blocks(block_number),
    from_address_id    INT REFERENCES addresses(id),
    to_address_id      INT REFERENCES addresses(id),
    value_wei          NUMERIC,
    gas_used           BIGINT,
    timestamp          TIMESTAMP
);

-- --------------------------------
-- Address ↔ Transaction Mapping
-- --------------------------------
CREATE INDEX IF NOT EXISTS idx_tx_from ON transactions(from_address_id);
CREATE INDEX IF NOT EXISTS idx_tx_to ON transactions(to_address_id);
CREATE INDEX IF NOT EXISTS idx_block_time ON blocks(timestamp);

-- ============================================
-- END SCHEMA
-- ============================================

-- ----------------
-- Entities
-- ----------------
CREATE TABLE IF NOT EXISTS entities (
    id                SERIAL PRIMARY KEY,
    label             VARCHAR(255),
    entity_type        VARCHAR(50), -- exchange, whale, institution, unknown
    confidence_score   NUMERIC(3,2), -- 0.00 - 1.00
    created_at         TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- --------------------------------
-- Address ↔ Entity Mapping
-- --------------------------------
CREATE TABLE IF NOT EXISTS address_entities (
    address_id         INT REFERENCES addresses(id),
    entity_id          INT REFERENCES entities(id),
    PRIMARY KEY (address_id, entity_id)
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_entity_type ON entities(entity_type);
CREATE INDEX IF NOT EXISTS idx_address_entity ON address_entities(entity_id);