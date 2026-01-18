from langgraph.graph import StateGraph, END
from state import GraphState
import nodes

def build_graph():
    builder=StateGraph(GraphState)

    builder.add_node("classify_intent", nodes.classify_intent)
    builder.add_node("route_memory_retrieval", nodes.route_memory_retrieval)
    builder.add_node("reason_with_memory", nodes.reason_with_memory)
    builder.add_node("evaluate_memory_writes",nodes.evaluate_memory_writes)
    builder.add_node("policy_guard", nodes.policy_guard)
    builder.add_node("conflict_detector", nodes.conflict_detector)
    builder.add_node("commit_or_discard", nodes.commit_or_discard)
    builder.add_node("finalize_response", nodes.finalize_response)

    builder.set_entry_point("classify_intent")

    builder.add_edge("classify_intent","route_memory_retrieval")
    builder.add_edge("route_memory_retrieval","reason_with_memory")
    builder.add_edge("reason_with_memory","evaluate_memory_writes")
    builder.add_edge("evaluate_memory_writes", "policy_guard")
    builder.add_edge("policy_guard","conflict_detector")
    builder.add_edge("conflict_detector","commit_or_discard")
    builder.add_edge("commit_or_discard","finalize_response")
    builder.add_edge("finalize_response",END)

    return builder.compile();