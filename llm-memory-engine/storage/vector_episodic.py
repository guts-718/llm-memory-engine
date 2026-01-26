from ast import Continue
from typing import List, Dict, Optional
from dataclasses import dataclass


class VectorStore:

    def similarity_search(self, embedding, top_k: int):
        return []

    def insert(self, embedding, metadata: dict):
        pass


@dataclass
class VectorSearchResult:
    memory_id: str
    score: float
    metadata: Dict



class VectorEpisodicAdapter:
    """
    Abstract vector DB adapter for episodic memory.
    Treats vector DB as a similarity index only.
    """

    def __init__(self, client):
        """
        client: vector DB client (Qdrant, Pinecone, etc)
        """
        self.client = client


    # write
    def upsert(self, *, memory_id: str, embedding: List[float], metadata: Dict)-> None:
        """
        metadata MUST include: 
        - user_id
        - session_id
        - confidence
        - created_at
        """

        self.client.upsert(
            id=memory_id,
            vector=embedding,
            payload=metadata
        )

    
    # read
    def search(self, *, user_id, query_embedding: List[float], top_k: int=5, min_score: float = 0.0) -> List[VectorSearchResult]:
        """
        Similarity search scoped by user_id.
        """

        raw_results = self.client.search(
            vector=query_embedding,
            top_k=top_k,
            filter={
                "user_id":user_id
            }
        )

        results: List[VectorSearchResult]=[]

        for r in raw_results:
            if r.score < min_score:
                continue

            results.append(
                VectorSearchResult(
                    memory_id=r.id,
                    score=r.score,
                    metadata=r.payload,
                )
             )       

        return results


    # delete
    def delete(self, *, memory_id: str) -> None:
        self.client.delete(id=memory_id)
    