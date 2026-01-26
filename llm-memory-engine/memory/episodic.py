# episodic memory
from memory.base import MemoryStore, MemoryRecord
from typing import List, Dict, Optional
import uuid
import time

class EpisodicMemory(MemoryStore):

    def read(self, user_id: str, query_embedding, min_confidence: float):
        return []

    def write(self, record: MemoryRecord):
        """
        record must contain:
        user_id, session_id, summary_text, embedding, confidence
        """
        pass

    def delete(self, memory_id: str):
        pass



class EpisodicMemoryRecord:
    def __init__(
        self,
        *,
        memory_id: str,
        user_id: str,
        session_id: str,
        summary: str,
        embedding: Optional[list],
        confidence: float,
        created_at: float,
        last_accessed: float,
    ):
        self.memory_id = memory_id
        self.user_id = user_id
        self.session_id = session_id
        self.summary = summary
        self.embedding = embedding  # placeholder for vector DB
        self.confidence = confidence
        self.created_at = created_at
        self.last_accessed = last_accessed

    def touch(self):
        self.last_accessed = time.time()

    def to_dict(self) -> Dict:
        return self.__dict__


class EpisodicMemoryStore:
    """
    In-memory episodic memory store.
    Represents experiential, non-authoritative memory.
    """

    def __init__(self):
        # user_id -> List[EpisodicMemoryRecord]
        self._store: Dict[str, List[EpisodicMemoryRecord]] = {}

    # ---------- WRITE ----------

    def write(
        self,
        *,
        user_id: str,
        session_id: str,
        summary: str,
        embedding: Optional[list],
        confidence: float,
    ) -> EpisodicMemoryRecord:
        """
        Append-only write.
        """
        now = time.time()
        record = EpisodicMemoryRecord(
            memory_id=str(uuid.uuid4()),
            user_id=user_id,
            session_id=session_id,
            summary=summary,
            embedding=embedding,
            confidence=confidence,
            created_at=now,
            last_accessed=now,
        )

        self._store.setdefault(user_id, []).append(record)
        return record

    # ---------- READ ----------

    def read(
        self,
        *,
        user_id: str,
        query_embedding: Optional[list] = None,
        min_confidence: float = 0.0,
        limit: int = 5,
    ) -> List[EpisodicMemoryRecord]:
        """
        Retrieval is similarity-based (placeholder) + confidence filtering.
        """
        records = self._store.get(user_id, [])

        # confidence filter first
        filtered = [
            r for r in records if r.confidence >= min_confidence
        ]

        # similarity search will be plugged in later
        # for now, recency-based fallback
        filtered.sort(key=lambda r: r.last_accessed, reverse=True)

        results = filtered[:limit]

        for r in results:
            r.touch()

        return results

    # ---------- MAINTENANCE ----------

    def all(self, *, user_id: str) -> List[EpisodicMemoryRecord]:
        return self._store.get(user_id, [])
