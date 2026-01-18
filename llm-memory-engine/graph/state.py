import time
from typing import TypedDict, List, Optional, Dict, Any
from typing_extensions import Annotated
from langgraph.graph.message import add_messages

class RetrievedMemory(TypedDict):
    memory_id: str
    tier: str # can be semantix, episodic, working
    confidence: float
    reason: str


class ProposedMemoryWrite(TypedDict):
    content: str
    tier: str
    confidence: float
    source: str
    decay_policy: str
    overwrite_policy: str

class GraphState(TypedDict):
    # identity and scope
    user_id: str
    session_id: str
    agent_id: str

    #input
    messages: Annotated[list, add_messages]
    user_input: str
    timestamp: float
    turn_id: int

    # ephimeral context
    active_intent: Optional[str]
    current_task_summary: Optional[str]

    # Retrieval results
    retrieved_semantic_memories: List[RetrievedMemory]
    retrieved_episodic_memories: List[RetrievedMemory]
    retrieved_working_memories: List[RetrievedMemory]


    # reasoning artifacts
    assumptions: List[str]
    hypotheses: List[str]
    confidence_estimate: Optional[float]

    # Memory write staging
    proposed_memory_writes: List[ProposedMemoryWrite]
    write_risk_score: Optional[float]
    policy_flags: List[str]


    # controls
    required_human_review: bool
    should_abort: bool
    retry_count: int




