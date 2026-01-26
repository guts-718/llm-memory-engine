from langgraph.graph import StateGraph, END
from state import GraphState
import nodes
import nodes_memory


def build_graph():
    builder = StateGraph(GraphState)

    builder.add_node("classify_intent", nodes.classify_intent)
    builder.add_node("fetch_memories", nodes_memory.fetch_memories)
    builder.add_node("reason_with_memory", nodes.reason_with_memory)
    builder.add_node("stage_memory_writes", nodes_memory.stage_memory_writes)
    builder.add_node("policy_guard", nodes.policy_guard)
    builder.add_node("commit_memory_writes", nodes_memory.commit_memory_writes)
    builder.add_node("finalize_response", nodes.finalize_response)

    builder.set_entry_point("classify_intent")

    builder.add_edge("classify_intent", "fetch_memories")
    builder.add_edge("fetch_memories", "reason_with_memory")
    builder.add_edge("reason_with_memory", "stage_memory_writes")
    builder.add_edge("stage_memory_writes", "policy_guard")
    builder.add_edge("policy_guard", "commit_memory_writes")
    builder.add_edge("commit_memory_writes", "finalize_response")
    builder.add_edge("finalize_response", END)

    return builder.compile()
