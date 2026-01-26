from memory.base import MemoryRecord, MemoryStore
from typing import Dict, List, Optional
import uuid
import time
class SemanticMemory(MemoryStore):
    def read(self, user_id: str, key: str):
        return []

    def write(self, record: MemoryRecord):
        """
        record must contain: user_id, key, val, confidence, source
        """
        pass

    def delete(self, memory_id: str):
        pass


from typing import Dict, List, Optional
import uuid
import time


class SemanticMemoryRecord:
    def __init__(
        self,
        *,
        memory_id: str,
        user_id: str,
        key: str,
        value: str,
        confidence: float,
        source: str,
        status: str,
        created_at: float,
        superseded_by: Optional[str] = None,
    ):
        self.memory_id = memory_id
        self.user_id = user_id
        self.key = key
        self.value = value
        self.confidence = confidence
        self.source = source
        self.status = status  # active | superseded | deleted
        self.created_at = created_at
        self.superseded_by = superseded_by

    def to_dict(self) -> Dict:
        return self.__dict__


class SemanticMemoryStore:
    """
    In-memory semantic memory store.
    Acts as the reference implementation for correctness.
    """

    def __init__(self):
        # user_id -> key -> List[SemanticMemoryRecord]
        self._store: Dict[str, Dict[str, List[SemanticMemoryRecord]]] = {}

    # read

    def get_active(self, *, user_id: str, key: str) -> Optional[SemanticMemoryRecord]:
        records = self._store.get(user_id, {}).get(key, [])
        for r in records:
            if r.status == "active":
                return r
        return None

    def get_all(self, *, user_id: str, key: str) -> List[SemanticMemoryRecord]:
        return self._store.get(user_id, {}).get(key, [])

    # write

    def write(
        self,
        *,
        user_id: str,
        key: str,
        value: str,
        confidence: float,
        source: str,
        allow_supersede: bool = True,
    ) -> SemanticMemoryRecord:
        """
        Writes a semantic memory record.
        Does NOT resolve conflicts automatically.
        """

        now = time.time()
        memory_id = str(uuid.uuid4())

        new_record = SemanticMemoryRecord(
            memory_id=memory_id,
            user_id=user_id,
            key=key,
            value=value,
            confidence=confidence,
            source=source,
            status="active",
            created_at=now,
        )

        self._store.setdefault(user_id, {}).setdefault(key, [])

        existing_active = self.get_active(user_id=user_id, key=key)

        if existing_active:
            if not allow_supersede:
                raise ValueError(
                    f"Active semantic memory exists for ({user_id}, {key})"
                )

            # mark old as superseded, but do not delete
            existing_active.status = "superseded"
            existing_active.superseded_by = memory_id

        self._store[user_id][key].append(new_record)
        return new_record

    # delete

    def delete(self, *, user_id: str, memory_id: str) -> bool:
        """
        Hard delete (rare; usually policy-driven).
        """
        for key, records in self._store.get(user_id, {}).items():
            for r in records:
                if r.memory_id == memory_id:
                    r.status = "deleted"
                    return True
        return False
