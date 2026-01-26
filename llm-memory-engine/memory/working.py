# short lived memory
from typing import Dict, Optional
import time

class WorkingMemory:

    def get(self, user_id: str, session_id: str):
        return None

    def set(self, user_id: str, session_id: str, content, ttl_seconds: int):
        pass

    def clear(self, user_id: str, session_id: str):
        pass

class WorkingMemoryRecord:
    def __init__(
        self,
        *,
        user_id: str,
        session_id: str,
        content: dict,
        created_at: float,
        ttl_seconds: int,
    ):
        self.user_id = user_id
        self.session_id = session_id
        self.content = content
        self.created_at = created_at
        self.ttl_seconds = ttl_seconds

    def is_expired(self) -> bool:
        return (time.time() - self.created_at) > self.ttl_seconds


class WorkingMemoryStore:
    """
    In-memory, session-scoped working memory.
    """

    def __init__(self):
        # (user_id, session_id) -> WorkingMemoryRecord
        self._store: Dict[tuple, WorkingMemoryRecord] = {}

    # ---------- WRITE ----------

    def set(
        self,
        *,
        user_id: str,
        session_id: str,
        content: dict,
        ttl_seconds: int = 900,
    ) -> None:
        record = WorkingMemoryRecord(
            user_id=user_id,
            session_id=session_id,
            content=content,
            created_at=time.time(),
            ttl_seconds=ttl_seconds,
        )
        self._store[(user_id, session_id)] = record

    # ---------- READ ----------

    def get(
        self,
        *,
        user_id: str,
        session_id: str,
    ) -> Optional[dict]:
        record = self._store.get((user_id, session_id))
        if not record:
            return None

        if record.is_expired():
            self.clear(user_id=user_id, session_id=session_id)
            return None

        return record.content

    # ---------- DELETE ----------

    def clear(
        self,
        *,
        user_id: str,
        session_id: str,
    ) -> None:
        self._store.pop((user_id, session_id), None)
