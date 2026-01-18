import time
from graph.graph import build_graph

graph = build_graph()

initial_state = {
    "user_id": "user_123",
    "session_id": "session_abc",
    "agent_id": "memory_engine_v1",

    "messages": [],
    "user_input": "My name is Rahul",
    "timestamp": time.time(),
    "turn_id": 1,

    "active_intent": None,
    "current_task_summary": None,

    "retrieved_semantic_memories": [],
    "retrieved_episodic_memories": [],
    "retrieved_working_memories": [],

    "assumptions": [],
    "hypotheses": [],
    "confidence_estimate": None,

    "proposed_memory_writes": [],
    "write_risk_score": None,
    "policy_flags": [],

    "requires_human_review": False,
    "should_abort": False,
    "retry_count": 0,
}

final_state = graph.invoke(initial_state)
print(final_state)
