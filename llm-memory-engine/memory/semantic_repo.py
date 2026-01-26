from typing import Optional, List, Dict
from storage.postgres_semantic import PostgresSemanticMemoryAdapter
from memory.conflict import detect_conflict, resolve_conflict


class SemanticMemoryRepository:
    """
    Semantic memory with postgres persistence + conflict handling.
    """

    def __init__(self, adapter: PostgresSemanticMemoryAdapter):
        self.adapter = adapter
    
    # read
    def get(self, *, user_id: str, key: str) -> Optional[Dict]:
        return self.adapter.get_active(user_id=user_id, key=key)

    
    def history(self, *, user_id: str, key: str) -> List[Dict]:
        return self.adapter.get_all_versions(user_id=user_id, key=key)

    
    def write(self, *, user_id: str, key: str, value: str, confidence: float, source: str)-> bool:
        """
        Returns True if write commited, False if blocked.
        """

        existing = self.adapter.get_active(user_id=user_id, key=key)

        if existing:
            if detect_conflict(existing["value"],value):
                decision = resolve_conflict(
                    old_confidence=existing["confidence"],
                    new_confidence=confidence
                )

                if decision == "keep_old":
                    return False
                
                if decision == "require_human_review":
                    return False
                

                new_id = self.adapter.insert(
                    user_id=user_id,
                    key=key,
                    value=value,
                    confidence=confidence,
                    source=source,
                )

                self.adapter.supersede(
                    old_memory_id=existing["memory_id"],
                    new_memory_id=new_id,
                )
                return True
            
            # no conflict
            self.adapter.insert(
                user_id=user_id,
                key=key,
                value=value,
                confidence=confidence,
                source=source,
            )
            return True