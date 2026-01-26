from typing import Optional, Dict

from requests import session
from storage.redis_working import RedisWorkingMemoryAdapter

class WorkingMemoryRepository:
    """
    Redis-backed workign memory
    """

    def __init__(self, adapter: RedisWorkingMemoryAdapter):
        self.adapter=adapter
    

    def set(self, *, user_id: str, session_id: str, content: Dict, ttl_seconds: int = 900)-> None:
        self.adapter.set(
            user_id=user_id,
            session_id=session_id,
            content=content,
            ttl_seconds=ttl_seconds,
        )


    def get(self, *, user_id: str, session_id: str)-> Optional[Dict]:
        return self.adapter.get(
            user_id=user_id,
            session_id=session_id,
        )
    
    def clear(self,*,user_id: str, session_id: str) -> None:
        self.adapter.clear(
            user_id=user_id,
            session_id=session_id,
        )