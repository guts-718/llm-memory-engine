import time
from typing import List
from storage.vector_episodic import VectorEpisodicAdapter, VectorSearchResult

class EpisodicMemoryRepository:
    """
    Episodic memory using Vector DB for similarity and SQL as metadata authority
    """

    def __init__(self, *, vector_adapter: VectorEpisodicAdapter, sql_adapter):
        self.vector=vector_adapter,
        self.sql=sql_adapter

    
    def write(self, *, memory_id: str, user_id: str, session_id: str, summary: str, embedding: list, confidence: float)-> None:

        now = time.time()
        # writing metadata
        self.sql.insert(
            memory_id=memory_id,
            user_id=user_id,
            session_id=session_id,
            summary=summary,
            confidence= confidence,
            created_at=now,

        )


        # write vector index
        self.vector.upsert(
            memory_id=memory_id,
            embedding=embedding,
            metadata={
                "user_id": user_id,
                "session_id": session_id,
                "confidence": confidence,
                "created_at": now,
            },
        )



        # read
        def search(self, *, user_id: str, query_embedding:list, top_k:int=5)->List[VectorSearchResult]:
            results=self.vector.search(
                user_id=user_id,
                query_embedding=query_embedding,
                top_k=top_k,
            )

            return results