from abc import ABC, abstractmethod
from typing import List, Dict, Any

class MemoryRecord(Dict[str, Any]):
    pass


class MemoryStore(ABC):
    @abstractmethod
    def read(self, **kwargs)-> List[MemoryRecord]:
        ...

    @abstractmethod
    def write(self, record: MemoryRecord) -> None:
        ...

    @abstractmethod
    def delete(self, memory_id: str)-> None:
        ...

