from langchain_core.runnables.graph import Graph
from state import GraphState

def classify_intent(state: GraphState) -> GraphState:
    # placeholder
    state["active_intent"]="general_conversation"
    return state


def route_memory_retrieval(state: GraphState)-> GraphState:
    # decides which tiers to retrieve from
    state["retrieved_semantic_memories"]=[]
    state["retrieved_episodic_memories"]=[]
    state["retrieved_working_memories"]=[]
    return state


def reason_with_memory(state: GraphState)-> GraphState:
    # reasoning state
    state["assumptions"]=[]
    state["hypotheses"]=[]
    state["confidence_estimate"]=.5
    return state


def evaluate_memory_writes(state: GraphState)-> GraphState:
    state["proposed_memory_writes"]=[]
    state["write_risk_score"]=0.0
    return state

def policy_guard(state: GraphState)-> GraphState:
    state["policy_flags"]=[]
    state["required_human_review"]=False
    return state

def conflict_detector(state: GraphState)-> GraphState:
    return state


def commit_or_discard(state: GraphState)-> GraphState:
    return state


def finalize_response(state: GraphState)-> GraphState:
    return state