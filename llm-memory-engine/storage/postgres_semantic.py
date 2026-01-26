import uuid
import psycopg2
from typing import Optional, List, Dict
from datetime import datetime


class PostgresSemanticMemoryAdapter:
    """
    Authoritative storage adapter for semantic memory.
    """

    def __init__(self, conn: psycopg2.extensions.connection):
        self.conn = conn

    # ---------- READ ----------

    def get_active(
        self,
        *,
        user_id: str,
        key: str,
    ) -> Optional[Dict]:
        query = """
        SELECT memory_id, user_id, key, value, confidence, source,
               status, created_at, superseded_by
        FROM semantic_memory
        WHERE user_id = %s AND key = %s AND status = 'active'
        LIMIT 1;
        """
        with self.conn.cursor() as cur:
            cur.execute(query, (user_id, key))
            row = cur.fetchone()

        return self._row_to_dict(row) if row else None

    def get_all_versions(
        self,
        *,
        user_id: str,
        key: str,
    ) -> List[Dict]:
        query = """
        SELECT memory_id, user_id, key, value, confidence, source,
               status, created_at, superseded_by
        FROM semantic_memory
        WHERE user_id = %s AND key = %s
        ORDER BY created_at ASC;
        """
        with self.conn.cursor() as cur:
            cur.execute(query, (user_id, key))
            rows = cur.fetchall()

        return [self._row_to_dict(r) for r in rows]

    # ---------- WRITE ----------

    def insert(
        self,
        *,
        user_id: str,
        key: str,
        value: str,
        confidence: float,
        source: str,
    ) -> str:
        """
        Inserts a new ACTIVE semantic memory.
        Assumes conflict resolution has already happened.
        """
        memory_id = str(uuid.uuid4())
        query = """
        INSERT INTO semantic_memory (
            memory_id, user_id, key, value,
            confidence, source, status, created_at
        )
        VALUES (%s, %s, %s, %s, %s, %s, 'active', %s);
        """
        with self.conn.cursor() as cur:
            cur.execute(
                query,
                (
                    memory_id,
                    user_id,
                    key,
                    value,
                    confidence,
                    source,
                    datetime.utcnow(),
                ),
            )
        self.conn.commit()
        return memory_id

    def supersede(
        self,
        *,
        old_memory_id: str,
        new_memory_id: str,
    ) -> None:
        query = """
        UPDATE semantic_memory
        SET status = 'superseded',
            superseded_by = %s
        WHERE memory_id = %s;
        """
        with self.conn.cursor() as cur:
            cur.execute(query, (new_memory_id, old_memory_id))
        self.conn.commit()

    # ---------- DELETE ----------

    def delete(
        self,
        *,
        memory_id: str,
    ) -> None:
        """
        Soft delete (recommended).
        """
        query = """
        UPDATE semantic_memory
        SET status = 'deleted'
        WHERE memory_id = %s;
        """
        with self.conn.cursor() as cur:
            cur.execute(query, (memory_id,))
        self.conn.commit()

    # ---------- INTERNAL ----------

    @staticmethod
    def _row_to_dict(row) -> Dict:
        return {
            "memory_id": row[0],
            "user_id": row[1],
            "key": row[2],
            "value": row[3],
            "confidence": row[4],
            "source": row[5],
            "status": row[6],
            "created_at": row[7],
            "superseded_by": row[8],
        }
