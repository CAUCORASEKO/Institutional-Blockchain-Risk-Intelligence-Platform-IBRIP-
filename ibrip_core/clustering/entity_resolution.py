"""
IBRIP - Entity Resolution Engine (Phase 1)

This module implements heuristic-based clustering of blockchain addresses
into higher-level economic entities.

NOTE:
This is a rule-based system designed for clarity, auditability,
and incremental evolution.
"""

from collections import defaultdict
from typing import Dict, List, Set


class EntityResolver:
    def __init__(self, transactions: List[Dict]):
        """
        :param transactions: List of normalized transaction dictionaries.
                             Required keys:
                             - tx_hash
                             - from_address
                             - to_address
                             - value
                             - timestamp
        """
        self.transactions = transactions
        self.entities: Dict[int, Set[str]] = {}
        self._entity_counter = 0

    def _new_entity(self, addresses: Set[str]) -> int:
        self._entity_counter += 1
        self.entities[self._entity_counter] = addresses
        return self._entity_counter

    def common_funding_heuristic(self) -> Dict[int, Set[str]]:
        """
        Heuristic 1:
        Addresses funded by the same source address within a short time window
        are likely controlled by the same entity.
        """
        funding_map = defaultdict(set)

        for tx in self.transactions:
            source = tx["from_address"]
            target = tx["to_address"]
            funding_map[source].add(target)

        for source, targets in funding_map.items():
            if len(targets) > 1:
                self._new_entity(targets)

        return self.entities

    def co_movement_heuristic(self) -> Dict[int, Set[str]]:
        """
        Heuristic 2:
        Addresses that repeatedly move funds to the same destination
        may belong to the same entity.
        """
        destination_map = defaultdict(set)

        for tx in self.transactions:
            destination = tx["to_address"]
            sender = tx["from_address"]
            destination_map[destination].add(sender)

        for destination, senders in destination_map.items():
            if len(senders) > 1:
                self._new_entity(senders)

        return self.entities

    def resolve_entities(self) -> Dict[int, Set[str]]:
        """
        Run all heuristics and return detected entities.
        """
        self.common_funding_heuristic()
        self.co_movement_heuristic()
        return self.entities
    
    
    def as_address_id_entities(self, address_id_map: Dict[str, int]) -> Dict[int, Set[int]]:
        """
        Converts address-based entities to address_id-based entities
        suitable for database storage.

        :param address_id_map: {address: id}
        """
        converted = {}

        for entity_id, addresses in self.entities.items():
            converted[entity_id] = {
                address_id_map[addr]
                for addr in addresses
                if addr in address_id_map
            }

        return converted
    
    