"""
IBRIP - Database Adapter

Responsible for persisting entities and address mappings
into PostgreSQL.

Design principles:
- Explicit SQL
- No hidden state
- Audit-friendly
"""

import psycopg2
from typing import Dict, Set


class DatabaseAdapter:
    def __init__(self, dsn: str):
        """
        :param dsn: PostgreSQL DSN string
        Example:
        postgres://user:password@localhost:5432/ibrip
        """
        self.dsn = dsn

    def _connect(self):
        return psycopg2.connect(self.dsn)

    def store_entity(self, label: str, entity_type: str, confidence: float) -> int:
        query = """
            INSERT INTO entities (label, entity_type, confidence_score)
            VALUES (%s, %s, %s)
            RETURNING id;
        """
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (label, entity_type, confidence))
                entity_id = cur.fetchone()[0]
        return entity_id

    def link_address_to_entity(self, address_id: int, entity_id: int):
        query = """
            INSERT INTO address_entities (address_id, entity_id)
            VALUES (%s, %s)
            ON CONFLICT DO NOTHING;
        """
        with self._connect() as conn:
            with conn.cursor() as cur:
                cur.execute(query, (address_id, entity_id))

    def store_entities_bulk(self, entities: Dict[int, Set[int]]):
        """
        :param entities: {entity_id: {address_ids}}
        """
        for _, address_ids in entities.items():
            entity_id = self.store_entity(
                label="Detected Entity",
                entity_type="unknown",
                confidence=0.7
            )
            for address_id in address_ids:
                self.link_address_to_entity(address_id, entity_id)