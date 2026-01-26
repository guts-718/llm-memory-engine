import json
import time
import redis 

from typing import Optional, Dict

class RedisStore:

    def get(self, key: str):
        return None

    def set(self, key: str, value, ttl: int):
        pass

    def delete(self, key: str):
        pass


class RedisWorkingMemoryAdapter:
    """
    Redis backed adapter for session-scoped working memory.
    """

    def __init__(self, redis_client: redis.Redis):
        self.redis = redis_client

    # keying
    @staticmethod
    def _key(user_id: str, session_id:str)-> str:
        return f"working: {user_id}: {session_id}"

    
    # write
    def set(self, *, user_id: str, session_id: str, content: Dict, ttl_seconds: 900)-> None:
        payload={
            "content":content,
            "created_at":time.time(),

        }

        key=self._key(user_id, session_id)

        self.redis.set(
            name=key,
            value=json.dumps(payload),
            ex=ttl_seconds,
        )


    def get(
        self,
        *,
        user_id: str,
        session_id: str,
    ) -> Optional[Dict]:
        key = self._key(user_id, session_id)
        raw = self.redis.get(key)

        if raw is None:
            return None

        try:
            payload = json.loads(raw)
            return payload.get("content")
        except json.JSONDecodeError:
            # corrupted value → fail safe
            self.clear(user_id=user_id, session_id=session_id)
            return None


    def clear(self, *, user_id: str, session_id:str)->None:
        key=self._key(user_id, session_id)
        self.redis.delete(key)

    